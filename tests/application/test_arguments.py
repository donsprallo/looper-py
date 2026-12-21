"""A number the simulation cannot take is refused in the library's words, before a request."""

from __future__ import annotations

import math
import warnings
from dataclasses import replace

import pytest

import looper.application.event_stream as event_stream
from doubles import ScriptedInspector
from looper import InvalidArgumentError, Simulation


@pytest.fixture
def inspector() -> ScriptedInspector:
    built = ScriptedInspector()
    built.description = replace(built.description, capabilities=("switch_networks",))
    return built


def test_a_negative_contact_is_refused_naming_it(inspector: ScriptedInspector) -> None:
    with pytest.raises(InvalidArgumentError, match="contact must be 0 or more, not -1"):
        Simulation(inspector).switching.set_fault("SW1", "K12", "STUCK_OPEN", contact=-1)

    assert inspector.switching_faults == []


@pytest.mark.parametrize("bad", [math.nan, math.inf, -1.0])
def test_a_fault_time_that_is_no_second_is_refused_naming_it(
    inspector: ScriptedInspector, bad: float
) -> None:
    with pytest.raises(InvalidArgumentError, match="at_s must be"):
        Simulation(inspector).switching.clear_fault("SW1", "K12", "STUCK_OPEN", at_s=bad)

    assert inspector.switching_faults == []


def test_a_negative_since_is_refused_before_the_stream_is_asked(
    inspector: ScriptedInspector,
) -> None:
    simulation = Simulation(inspector)
    with pytest.raises(InvalidArgumentError, match="since must be 0 or more, not -1"):
        simulation.read_events(since=-1)
    with pytest.raises(InvalidArgumentError, match="since must be"):
        list(simulation.exchanges(since=-5))

    assert not any("read events" in asked for asked in inspector.asked)


def test_a_history_window_before_zero_is_refused(inspector: ScriptedInspector) -> None:
    with pytest.raises(InvalidArgumentError, match="since_s must be 0 or more seconds, not -1"):
        Simulation(inspector).registers().history(since_s=-1)


def test_a_negative_span_to_advance_is_refused(inspector: ScriptedInspector) -> None:
    simulation = Simulation(inspector)
    with pytest.raises(InvalidArgumentError, match="seconds must be 0 or more"):
        simulation.advance(-0.5)
    with pytest.raises(InvalidArgumentError, match="microseconds must be 0 or more"):
        simulation.advance_microseconds(-3)
    with pytest.raises(InvalidArgumentError, match="seconds must be a finite"):
        simulation.advance(math.nan)


def test_it_is_still_a_value_error() -> None:
    assert issubclass(InvalidArgumentError, ValueError)


def test_the_first_page_that_lost_events_warns_once(inspector: ScriptedInspector) -> None:
    event_stream._lost_warned = False  # noqa: SLF001 -- one warning per process; reset for the test
    inspector.lost_events = 7
    simulation = Simulation(inspector)

    with pytest.warns(RuntimeWarning, match="lost events"):
        simulation.read_events()
    inspector.reads = 0
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        simulation.read_events()
