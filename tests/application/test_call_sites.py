"""Which line set a pin, expected and asked through the port (looper-srv#15)."""

from __future__ import annotations

from dataclasses import replace

import pytest

from doubles import ScriptedInspector
from looper import CallSite, Pin, PinChange, Simulation, SimulationRefusedError
from looper.application.expectations import Expectations

LED = Pin(pin_id=4, name="LED", level="low", is_drivable=False)
BUTTON = Pin(pin_id=5, name="BUTTON", level="high", is_drivable=True)
TOGGLE = CallSite(0x100, "/work/blinky/src/app.c", 73, "led_toggle", "app.c:73 in led_toggle()")


@pytest.fixture
def inspector() -> ScriptedInspector:
    """Blinky: the firmware toggles LED from app.c:73, a client drives BUTTON."""
    built = ScriptedInspector()
    built.description = replace(built.description, capabilities=("call_sites",))
    built.pins = (LED, BUTTON)
    built.call_site_lines = {TOGGLE.call_site: TOGGLE}
    built.pin_changes = (
        PinChange(4, 10, high=True, source="firmware", call_site=0x100),
        PinChange(5, 20, high=False, source="client"),
        PinChange(4, 30, high=False, source="firmware", call_site=0x100),
    )
    return built


def test_a_pin_set_from_the_line_expected_is_met(inspector: ScriptedInspector) -> None:
    check = Expectations(inspector)
    check.pin("LED").set_from("app.c", 73)

    report = check.evaluate(for_seconds=0.1)

    assert report, report.summary
    assert report.outcomes[0].observed == "2 changes, all from app.c:73 in led_toggle()"


def test_each_call_site_of_the_pin_is_named_once(inspector: ScriptedInspector) -> None:
    check = Expectations(inspector)
    check.pin("LED").set_from("app.c", 73)

    check.evaluate(for_seconds=0.1)

    assert inspector.call_site_asks == [(0x100,)]


def test_a_window_without_a_line_expected_names_none(inspector: ScriptedInspector) -> None:
    Expectations(inspector).firmware_is_alive().evaluate(for_seconds=0.1)

    assert inspector.call_site_asks == []


def test_a_server_that_does_not_name_call_sites_is_refused_up_front(
    inspector: ScriptedInspector,
) -> None:
    inspector.description = replace(inspector.description, capabilities=())
    check = Expectations(inspector)
    check.pin("LED").set_from("app.c", 73)

    with pytest.raises(SimulationRefusedError, match="CAPABILITY_CALL_SITES"):
        check.evaluate(for_seconds=0.1)


def test_a_simulation_names_call_sites_by_address_and_leaves_out_zero(
    inspector: ScriptedInspector,
) -> None:
    named = Simulation(inspector).call_sites([0x100, 0, 0x100, 0x999])

    assert named == {0x100: TOGGLE}
    assert inspector.call_site_asks == [(0x100, 0x999)]


def test_no_call_site_to_name_asks_nothing(inspector: ScriptedInspector) -> None:
    assert Simulation(inspector).call_sites([0]) == {}
    assert inspector.call_site_asks == []
