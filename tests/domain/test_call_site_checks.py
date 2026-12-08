"""The line a pin is set from, checked against what the window saw (looper-srv#15)."""

from __future__ import annotations

from looper.domain.checks import SetFrom
from looper.domain.model import CallSite, Observation, PinChange

TOGGLE = CallSite(0x100, "/work/blinky/src/app.c", 73, "led_toggle", "app.c:73 in led_toggle()")
STEP = CallSite(0x200, "/work/blinky/src/app.c", 198, "app_step", "app.c:198 in app_step()")


def _observed(*changes: PinChange) -> Observation:
    return Observation(
        samples=(),
        exchanges=(),
        timings=(),
        elapsed_seconds=1.0,
        pin_changes=changes,
        pin_ids={"LED": 4, "BUTTON": 5},
        call_sites={TOGGLE.call_site: TOGGLE, STEP.call_site: STEP},
    )


def _set_from(call_site: int, sim_us: int = 0) -> PinChange:
    return PinChange(4, sim_us, high=True, source="firmware", call_site=call_site)


def test_a_path_is_compared_by_its_name_or_its_end_at_a_directory_edge() -> None:
    assert TOGGLE.lies_on("app.c", 73)
    assert TOGGLE.lies_on("src/app.c", 73)
    assert TOGGLE.lies_on("src\\app.c", 73)
    assert not TOGGLE.lies_on("pp.c", 73)
    assert not TOGGLE.lies_on("app.c", 74)


def test_every_change_from_the_line_is_met_and_names_it() -> None:
    outcome = SetFrom("LED", "app.c", 73).evaluate(_observed(_set_from(0x100), _set_from(0x100)))

    assert outcome.met
    assert outcome.expected == "every change set from app.c:73"
    assert outcome.observed == "2 changes, all from app.c:73 in led_toggle()"


def test_a_change_from_another_line_fails_and_the_lines_found_are_counted() -> None:
    observed = _observed(_set_from(0x200), _set_from(0x100), _set_from(0x200), _set_from(0x999))

    outcome = SetFrom("LED", "app.c", 73).evaluate(observed)

    assert not outcome.met
    assert outcome.observed == (
        "4 changes, from app.c:198 in app_step() (2), app.c:73 in led_toggle() (1), "
        "an unknown line (1)"
    )


def test_changes_a_client_made_are_not_the_firmware_s() -> None:
    by_client = PinChange(4, 0, high=True, source="client")

    outcome = SetFrom("LED", "app.c", 73).evaluate(_observed(by_client, _set_from(0x100)))

    assert outcome.met
    assert outcome.observed == "1 change, all from app.c:73 in led_toggle()"


def test_a_pin_the_firmware_did_not_change_fails() -> None:
    outcome = SetFrom("LED", "app.c", 73).evaluate(_observed())

    assert not outcome.met
    assert outcome.observed == "the firmware did not change it"


def test_an_unknown_pin_names_the_pins_there_are() -> None:
    outcome = SetFrom("BUZZER", "app.c", 73).evaluate(_observed())

    assert not outcome.met
    assert outcome.observed == "no pin named 'BUZZER'; the firmware registered BUTTON, LED"
