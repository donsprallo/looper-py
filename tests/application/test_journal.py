"""The recorded events read by kind: a pin's edges, the calls, the task switches."""

from __future__ import annotations

import warnings
from dataclasses import replace

import pytest

from doubles import ScriptedInspector
from looper import FirmwareCall, Pin, PinChange, Simulation, SimulationRefusedError, TaskSwitch
from looper.application import journal_reading
from looper.domain.model.event_loss import EventLoss

LED = 1
EDGES = tuple(
    PinChange(
        pin_id=pin_id,
        sim_us=100 * number,
        high=number % 2 == 0,
        source="firmware",
        event_seq=number,
    )
    for number, pin_id in enumerate((LED, 2, LED, 2, 2, LED))
)


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(journal_reading, "POLL_SECONDS", 0.0)


@pytest.fixture
def inspector() -> ScriptedInspector:
    """A recording of two pins, longer than one page."""
    scripted = ScriptedInspector()
    scripted.pins = (Pin(LED, "LED", "low", is_drivable=False),)
    scripted.recorded = EDGES
    scripted.run = replace(scripted.run, now_us=500)
    scripted.journal_now_us = 500
    return scripted


def test_a_pin_s_edges_are_read_over_every_page(inspector: ScriptedInspector) -> None:
    edges = Simulation(inspector).pin_edges("LED")

    assert [(one.sim_us, one.high) for one in edges] == [(0, True), (200, True), (500, False)]


def test_only_the_edges_since_a_moment_are_read(inspector: ScriptedInspector) -> None:
    edges = Simulation(inspector).pin_edges("LED", since_us=200)

    assert [one.sim_us for one in edges] == [200, 500]


def test_the_reading_waits_until_the_log_stands_where_the_clock_does(
    inspector: ScriptedInspector,
) -> None:
    inspector.journal_reads_behind = 3

    assert len(Simulation(inspector).pin_edges("LED")) == 3


def test_a_pin_the_firmware_does_not_have_is_refused(inspector: ScriptedInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="no pin named 'LAMP'; it has LED"):
        Simulation(inspector).pin_edges("LAMP")


def test_a_recording_cleared_meanwhile_is_refused(inspector: ScriptedInspector) -> None:
    inspector.journal_cleared = True

    with pytest.raises(SimulationRefusedError, match="cleared while it was being read"):
        Simulation(inspector).pin_edges("LED")


def test_every_reading_with_holes_warns(inspector: ScriptedInspector) -> None:
    inspector.journal_lost = EventLoss(in_the_ring=7)
    simulation = Simulation(inspector)

    for _ in range(2):
        with pytest.warns(RuntimeWarning, match="recorded pins may have holes, and 7 events"):
            simulation.pin_edges("LED")


def test_a_whole_reading_does_not_warn(inspector: ScriptedInspector) -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        Simulation(inspector).pin_edges("LED")


CALLS = tuple(
    FirmwareCall(function, sim_us=100 * number, event_seq=number)
    for number, function in enumerate(("millis", "gpio_set", "millis", "millis"))
)


def test_the_calls_come_in_their_order(inspector: ScriptedInspector) -> None:
    inspector.recorded = CALLS

    calls = Simulation(inspector).calls()

    assert [one.function for one in calls] == ["millis", "gpio_set", "millis", "millis"]


def test_the_calls_of_one_function_since_a_moment(inspector: ScriptedInspector) -> None:
    inspector.recorded = CALLS

    calls = Simulation(inspector).calls("millis", since_us=100)

    assert [one.sim_us for one in calls] == [200, 300]


def test_the_task_switches_say_why(inspector: ScriptedInspector) -> None:
    inspector.recorded = (
        TaskSwitch(0, "", "producer", "start"),
        TaskSwitch(5, "producer", "consumer", "block", event_seq=1),
        TaskSwitch(9, "consumer", "producer", "race", event_seq=2),
    )

    switches = Simulation(inspector).task_switches(since_us=1)

    assert [one.reason for one in switches] == ["block", "race"]
