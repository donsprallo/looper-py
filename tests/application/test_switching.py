"""Switch networks from a test: state, paths, faults, events and a window's expectations."""

from __future__ import annotations

from dataclasses import replace

import pytest

from doubles import ScriptedInspector
from looper import Simulation, SimulationRefusedError
from looper.domain.model.switching import NetGroup, SwitchingFaultKind, SwitchingState
from looper.domain.model.switching_marks import NO_SWITCH_NETWORKS, SwitchingMark, SwitchingMarkKind


def _group(at_us: int, *nets: str) -> SwitchingMark:
    return SwitchingMark(
        at_us, "SW1", SwitchingMarkKind.GROUP, group=NetGroup(nets), event_seq=at_us
    )


@pytest.fixture
def inspector() -> ScriptedInspector:
    """The matrix with K12 welded; K1 joins IN1 to OUT1 at 10 ms and K5 IN2 at 10.2 ms."""
    built = ScriptedInspector()
    built.description = replace(built.description, capabilities=("switch_networks",))
    built.switching_marks = (
        _group(10_000, "IN1", "OUT1"),
        _group(10_100, "IN1"),
        _group(10_100, "OUT1"),
        _group(10_200, "IN2", "OUT1"),
    )
    return built


def test_the_only_network_is_read_without_its_name(inspector: ScriptedInspector) -> None:
    switching = Simulation(inspector).switching

    assert switching.network().name == "SW1"
    assert switching.observe().names == ("SW1",)
    with pytest.raises(KeyError, match="no switch network 'SW9'"):
        switching.network("SW9")


def test_a_path_goes_to_the_only_network(inspector: ScriptedInspector) -> None:
    path = Simulation(inspector).switching.path("IN3", "OUT4")

    assert path.connected and path.through == ("K12",)
    assert inspector.paths_asked == [("SW1", "IN3", "OUT4")]


def test_without_a_network_a_path_needs_one_and_says_how_to_describe_it(
    inspector: ScriptedInspector,
) -> None:
    inspector.switching_state = SwitchingState(empty_text="Describe a switch network ...")

    with pytest.raises(KeyError, match="Describe a switch network"):
        Simulation(inspector).switching.path("IN3", "OUT4")


def test_a_fault_names_an_element_or_a_stage_and_takes_a_time(inspector: ScriptedInspector) -> None:
    switching = Simulation(inspector).switching

    switching.set_fault("SW1", "K12", "stuck_closed", contact=1)
    switching.set_fault(
        "SW1", "U7 ch 5", SwitchingFaultKind.CONTROL_DEAD, at_s=0.002, until_restart=True
    )
    switching.clear_fault("SW1", "K12", "STUCK_CLOSED")

    welded, dead, cleared = inspector.switching_faults
    assert (welded.element, welded.kind, welded.contact, welded.at_us) == (
        "K12",
        SwitchingFaultKind.STUCK_CLOSED,
        1,
        None,
    )
    assert (dead.element, dead.stage, dead.at_us, dead.until_restart) == (
        "",
        "U7 ch 5",
        2_000,
        True,
    )
    assert (cleared.set, cleared.element) == (False, "K12")


def test_a_fault_that_is_none_is_refused_before_it_goes_out(inspector: ScriptedInspector) -> None:
    with pytest.raises(ValueError, match="WELDED is no fault"):
        Simulation(inspector).switching.set_fault("SW1", "K12", "WELDED")
    with pytest.raises(SimulationRefusedError, match="SW1 has no element K99"):
        Simulation(inspector).switching.set_fault("SW1", "K99", "STUCK_OPEN")

    assert inspector.switching_faults == []


def test_the_events_are_read_from_the_stream(inspector: ScriptedInspector) -> None:
    marks = list(Simulation(inspector).switching.events())

    assert [mark.sim_us for mark in marks] == [10_000, 10_100, 10_100, 10_200]


def test_a_window_judges_paths_rules_and_break_before_make(inspector: ScriptedInspector) -> None:
    check = Simulation(inspector).expect()
    check.path("IN1", "OUT1").connected(within_seconds=0.02)
    check.path("IN3", "OUT4").connected(within_seconds=0)
    check.path("IN1", "IN2").never_connected()
    check.break_before_make("OUT*", min_gap_seconds=0.0005)
    check.switching("SW1").no_rule_broken()
    check.switching().within_budget()

    report = check.evaluate(for_seconds=0.05)

    assert [outcome.met for outcome in report.outcomes] == [True, True, True, False, True, True]
    assert report.outcomes[3].observed == (
        "1 time(s), first at 10.2 ms: OUT1 changed partners 100 µs apart"
    )


def test_a_window_without_a_switching_expectation_does_not_read_the_networks(
    inspector: ScriptedInspector,
) -> None:
    inspector.description = replace(inspector.description, capabilities=())
    check = Simulation(inspector).expect().firmware_is_alive()

    report = check.evaluate(for_seconds=0.01)

    assert len(report.outcomes) == 1


def test_a_window_over_a_project_without_networks_says_so(inspector: ScriptedInspector) -> None:
    inspector.switching_state = SwitchingState(empty_text="Describe a switch network ...")
    check = Simulation(inspector).expect()
    check.path("IN1", "OUT1").connected()

    report = check.evaluate(for_seconds=0.01)

    assert report.outcomes[0].observed == NO_SWITCH_NETWORKS


def test_a_server_without_switch_networks_refuses_the_window(inspector: ScriptedInspector) -> None:
    inspector.description = replace(inspector.description, capabilities=())
    check = Simulation(inspector).expect()
    check.switching().no_rule_broken()

    with pytest.raises(SimulationRefusedError, match="CAPABILITY_SWITCH_NETWORKS"):
        check.evaluate(for_seconds=0.01)
