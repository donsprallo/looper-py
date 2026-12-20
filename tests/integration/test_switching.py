"""A switch network from a test, against looper-srv (circuit simulation, stage D).

The fixture switch_matrix (looper-docs) has 32 relays K(r, c) between INr
and OUTc behind four ULN2803 on two MCP23017, and an ADG1408 that puts a
row onto MEAS. Its firmware selects IN3 at 5 ms, closes K1 at 10 ms, swaps
to K5 at 20/21 ms and closes both at 40 ms, which joins IN1 and IN2.

The test welds K12 (IN3 to OUT4) before the first microsecond and judges
the first 50 ms; the server runs the same as a scenario beside it, and both
must judge alike. The network's own break-before-make rule (``OUT*``,
0.5 ms) is the reference of the library's.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator

import pytest

import looper
from looper.domain.model.switching_marks import SwitchingMarkKind
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "switch_matrix" / "looper.toml"

#: The same 50 ms as a scenario: srv's verdicts are the reference.
SCENARIO = """
[scenario]
name = "matrix-rules"
duration = "50 ms"

[start]
faults = [{ element = "K12", kind = "STUCK_CLOSED" }]

[[expect]]
path = ["IN1", "OUT1"]
connected = true

[[expect]]
path = ["IN3", "OUT4"]
connected = true

[[expect]]
path = ["IN1", "IN2"]
never_connected = true

[[expect]]
rules_kept = "SW1"

[[expect]]
budget_kept = "*"
"""


@pytest.fixture(scope="module")
def simulation() -> Iterator[looper.Simulation]:
    """The matrix on a halted clock at 0 s, K12 welded."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with run_alone(DEFINITION, virtual=True) as started:
        started.switching.set_fault("SW1", "K12", "STUCK_CLOSED")
        yield started


@pytest.fixture(scope="module")
def report(simulation: looper.Simulation) -> looper.ExpectationReport:
    """The first 50 ms judged as the scenario judges them, plus break before make."""
    check = simulation.expect()
    check.path("IN1", "OUT1").connected()
    check.path("IN3", "OUT4").connected()
    check.path("IN1", "IN2").never_connected()
    check.switching("SW1").no_rule_broken()
    check.switching().within_budget()
    check.break_before_make("OUT*", min_gap_seconds=0.0005)
    return check.evaluate(for_seconds=0.05)


def test_the_network_is_described_with_every_chain(simulation: looper.Simulation) -> None:
    network = simulation.switching.describe().network("SW1")

    assert (network.rows[0], network.columns[-1]) == ("IN1", "OUT4")
    assert len(network.elements) == 40
    assert all(element.chain_text for element in network.elements)


def test_the_window_is_judged_as_the_server_judges_the_scenario(
    simulation: looper.Simulation, report: looper.ExpectationReport
) -> None:
    result = simulation.scenario.run(toml_text=SCENARIO, write_report=False)

    ours = [(outcome.met, outcome.observed) for outcome in report.outcomes[:5]]
    theirs = [(outcome.met, outcome.value_text) for outcome in result.outcomes]
    assert ours == theirs
    assert theirs[0] == (True, "connected at 13.25 ms")


def test_break_before_make_breaks_as_often_as_the_runtime_s_rule(
    simulation: looper.Simulation, report: looper.ExpectationReport
) -> None:
    timing = [
        mark
        for mark in simulation.switching.events()
        if mark.kind is SwitchingMarkKind.TIMING and "changed partners" in mark.text
    ]

    outcome = report.outcomes[5]
    assert not outcome.met
    assert outcome.observed.startswith(f"{len(timing)} time(s), first at 5.001 ms: OUT4")


def test_the_welded_relay_is_on_the_path_and_shows_its_fault(
    simulation: looper.Simulation, report: looper.ExpectationReport
) -> None:
    path = simulation.switching.path("IN3", "OUT4")
    k12 = simulation.switching.network("SW1").element("K12")

    assert path.connected and path.through == ("K12",)
    assert k12.fault is looper.SwitchingFaultKind.STUCK_CLOSED
    assert k12.fault_text == "Stuck closed · Contact welded"


def test_a_fault_on_an_element_the_network_lacks_is_refused(simulation: looper.Simulation) -> None:
    with pytest.raises(looper.SimulationRefusedError, match="SW1 has no element K99"):
        simulation.switching.set_fault("SW1", "K99", "STUCK_OPEN")
