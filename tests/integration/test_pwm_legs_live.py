"""The half bridge test firmware of looper: its legs read, expected and fed to a motor's model.

U, V and W are half bridges of one timer at 20 kHz and 40 %, FAN is an
ordinary PWM between them. The firmware commutates in six steps, open loop:
into step n + 1 at 2.2 ms, 4.2 ms, ... 18.2 ms, and stops at 20 ms. A copy
of it whose table has steps 3 and 4 swapped is the firmware with the bug a
commutation check is there for.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them. ``LOOPER_FIXTURES`` points at the fixtures elsewhere.
"""

from __future__ import annotations

import shutil
import time
from collections.abc import Iterator
from pathlib import Path

import pytest

import looper
from looper import SIX_STEP_BACKWARD, SIX_STEP_FORWARD, PwmChange, PwmLeg
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "pwm_legs" / "looper.toml"

#: Steps 3 and 4 of the firmware's own table.
STEP_3 = "    {BOARD_STATE_OFF, BOARD_STATE_CHOP, BOARD_STATE_LOW},\n"
STEP_4 = "    {BOARD_STATE_LOW, BOARD_STATE_CHOP, BOARD_STATE_OFF},\n"
#: Past the ninth commutation at 18.2 ms, before the stop at 20 ms.
TURNING_S = 0.019


def _started(definition: Path) -> Iterator[looper.Simulation]:
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with run_alone(definition, virtual=True) as started:
        yield started


@pytest.fixture
def simulation() -> Iterator[looper.Simulation]:
    """The inverter firmware, built, started on a halted clock and attached to."""
    yield from _started(DEFINITION)


@pytest.fixture
def swapped(tmp_path: Path) -> Iterator[looper.Simulation]:
    """The same firmware with steps 3 and 4 of its table swapped, in a directory of its own."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    project = tmp_path / "pwm_legs"
    shutil.copytree(DEFINITION.parent, project, ignore=shutil.ignore_patterns("build", ".looper"))
    source = project / "src" / "app.c"
    written = source.read_text(encoding="utf-8")
    assert STEP_3 + STEP_4 in written, "the fixture's table is no longer the one swapped here"
    source.write_text(written.replace(STEP_3 + STEP_4, STEP_4 + STEP_3), encoding="utf-8")
    yield from _started(project / DEFINITION.name)


def _changes(simulation: looper.Simulation, since: int = 0) -> tuple[list[PwmChange], int]:
    """The changes of the outputs up to now, and where the next event comes.

    Read once the log caught up with the clock. A window clears what was
    recorded before it, so a reading after one goes on from the number the
    reading before it gave.
    """
    now_us = round(simulation.simulated_seconds * 1_000_000)
    changes: list[PwmChange] = []
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        page = simulation.read_events(since)
        changes.extend(page.pwm_changes)
        if page.next_event_seq == since and page.sim_now_us >= now_us:
            return changes, since
        since = page.next_event_seq
    raise AssertionError("the event log did not catch up")


def test_a_leg_is_read_with_its_pins_its_dead_time_and_its_state(
    simulation: looper.Simulation,
) -> None:
    simulation.advance(0.001)

    phase, floating, fan = (simulation.pwm(name) for name in ("U", "W", "FAN"))

    assert (phase.complementary, phase.pin, phase.complementary_pin) == (
        True,
        "BOARD_PIN_UH",
        "BOARD_PIN_UL",
    )
    assert phase.deadtime_ns >= 300, "what the switches of this board need"
    assert (phase.leg, phase.leg_text) == (PwmLeg.CHOP, "chopping, both switches")
    assert (floating.leg, floating.leg_text) == (PwmLeg.OFF, "floating")
    assert (fan.complementary, fan.leg, fan.deadtime_ns) == (False, None, 0)


def test_the_firmware_commutates_forward_and_each_phase_takes_its_states(
    simulation: looper.Simulation,
) -> None:
    simulation.advance(0.001)
    check = simulation.expect()
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD, at_least=9)
    check.pwm("U").takes_legs(PwmLeg.CHOP, PwmLeg.OFF, PwmLeg.LOW, PwmLeg.OFF, PwmLeg.CHOP)
    check.pwm("U").frequency(20_000)

    report = check.evaluate(for_seconds=TURNING_S - 0.001)

    assert report, report.summary
    assert report.outcomes[0].observed == "9 commutations in order"


def test_a_window_from_power_on_holds_the_start_of_the_motor(
    simulation: looper.Simulation,
) -> None:
    check = simulation.expect()
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD)

    report = check.evaluate(for_seconds=TURNING_S)

    assert report, report.summary


def test_the_firmware_turns_backward_only_with_two_phases_exchanged(
    simulation: looper.Simulation,
) -> None:
    """Exchanging two phases is how a motor is reversed: named so, the same events are backward."""
    simulation.advance(0.001)
    check = simulation.expect()
    check.commutation("U", "V", "W").follows(SIX_STEP_BACKWARD)
    check.commutation("W", "V", "U").follows(SIX_STEP_BACKWARD, at_least=9)

    report = check.evaluate(for_seconds=TURNING_S - 0.001)

    against, exchanged = report.outcomes
    assert not against.met
    assert "one step back" in against.observed
    assert exchanged.met, exchanged.line


def test_the_stop_of_the_bridge_ends_the_order_with_its_time(
    simulation: looper.Simulation,
) -> None:
    simulation.advance(0.001)
    check = simulation.expect()
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD)

    report = check.evaluate(for_seconds=0.021)

    assert not report
    seen = report.outcomes[0].observed
    assert "followed at 20" in seen
    assert "no step of the table (U off, V off, W off)" in seen


def test_a_firmware_that_stands_still_does_not_pass(simulation: looper.Simulation) -> None:
    simulation.advance(0.0025)
    check = simulation.expect()
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD)

    report = check.evaluate(for_seconds=0.001)

    assert report.outcomes[0].observed == "0 commutations in order"
    assert not report


def test_a_wrong_order_fails_with_the_step_its_time_and_the_one_expected(
    swapped: looper.Simulation,
) -> None:
    swapped.advance(0.001)
    _, begins_at = _changes(swapped)
    check = swapped.expect()
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD)

    report = check.evaluate(for_seconds=TURNING_S - 0.001)

    assert not report
    changes, _ = _changes(swapped, begins_at)
    commutation = next(change.since_ns for change in changes if change.sim_us >= 4_000)
    assert report.outcomes[0].observed == (
        "step 2 (U chop, V off, W low) followed at "
        f"{commutation / 1_000_000:g} ms by step 4 (U low, V chop, W off) – 1 step skipped, "
        "expected step 3 (U off, V chop, W low); commutations in order before it: 1"
    )


def test_three_phases_taken_by_one_commutation_are_one_joint_state(
    swapped: looper.Simulation,
) -> None:
    """From step 2 to 4 all three phases change: three events, one nanosecond, one step."""
    swapped.advance(0.001)
    _, begins_at = _changes(swapped)
    first, second, third, fourth, *rest = SIX_STEP_FORWARD
    check = swapped.expect()
    check.commutation("U", "V", "W").follows((first, second, fourth, third, *rest), at_least=9)

    report = check.evaluate(for_seconds=TURNING_S - 0.001)

    assert report, report.summary
    assert report.outcomes[0].observed == "9 commutations in order"
    changes, _ = _changes(swapped, begins_at)
    together = [change for change in changes if 4_000 <= change.sim_us < 6_000]
    assert len(together) == 3
    assert len({change.pwm_id for change in together}) == 3
    assert len({change.since_ns for change in together}) == 1


def _motor(simulation: looper.Simulation) -> looper.SignalGraph:
    graph = looper.SignalGraph()
    for name in ("U", "V", "W"):
        graph = graph.pwm_leg(name, simulation.pwm(name).pwm_id)
    drive = simulation.model("BldcDrive")
    assert drive.gate_inputs == ("leg_a", "leg_b", "leg_c")
    return (
        graph.value("supply", 24.0)
        .value("load", 0.0)
        .model("motor", drive.name, inputs=["U", "V", "W", "supply", "load"])
        .probe("CURRENT_A", "motor", output=drive.output("current_a"), sample_us=100)
    )


def test_the_legs_drive_the_motor_s_model(simulation: looper.Simulation) -> None:
    """At 40 % of 24 V, U chopping against V low, A's current rises to amperes within 2 ms."""
    simulation.apply_signal_graph(_motor(simulation))
    current = simulation.probe("CURRENT_A")
    check = simulation.expect()
    check.channel(current.channel_id, current.name).reaches(3.0, tolerance=2.5)

    report = check.evaluate(for_seconds=0.002)

    assert report, report.summary


def test_a_leg_read_by_anything_but_a_gate_is_refused_with_the_server_s_sentence(
    simulation: looper.Simulation,
) -> None:
    phase = simulation.pwm("U").pwm_id
    graph = looper.SignalGraph().pwm_leg("u", phase)

    with pytest.raises(looper.SimulationRefusedError) as refused:
        simulation.apply_signal_graph(graph.operation("size", looper.SignalNodeKind.ABS, "u"))

    assert str(refused.value) == (
        "The switches of U can only feed a gate input of a model. "
        "For its average, use the channel BOARD_CHANNEL_U."
    )


def test_an_ordinary_output_has_no_switches_to_follow(simulation: looper.Simulation) -> None:
    fan = simulation.pwm("FAN").pwm_id
    check = simulation.expect()
    check.pwm("FAN").takes_legs(PwmLeg.CHOP)

    report = check.evaluate(for_seconds=0.001)

    assert report.outcomes[0].observed == (
        "FAN is no PWM leg: it has no complementary = true in contract.toml"
    )
    with pytest.raises(looper.SimulationRefusedError, match="FAN"):
        simulation.apply_signal_graph(looper.SignalGraph().pwm_leg("fan", fan))
