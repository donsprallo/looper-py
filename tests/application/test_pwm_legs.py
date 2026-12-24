"""PWM legs expected through the port: what the window reads, and when it is refused."""

from __future__ import annotations

from dataclasses import replace

import pytest

from doubles import ScriptedInspector
from looper import (
    SIX_STEP_BACKWARD,
    SIX_STEP_FORWARD,
    ClockMode,
    PwmChange,
    PwmLeg,
    PwmMeasurement,
    PwmOutput,
    PwmOutputs,
    RunStatus,
    SimulationRefusedError,
)
from looper.application.expectations import Expectations


def _step(count: int) -> tuple[PwmChange, ...]:
    """The commutation into step `count` + 1, W's event first."""
    at_us = 1_000 * count
    legs = SIX_STEP_FORWARD[count % 6]
    return tuple(
        PwmChange(phase + 1, at_us, True, 0.4, 50_000, legs[phase], at_us * 1_000)
        for phase in (2, 1, 0)
    )


@pytest.fixture
def inspector() -> ScriptedInspector:
    """A motor that stands at step 1 and commutates every millisecond."""
    built = ScriptedInspector()
    built.description = replace(built.description, capabilities=("pwm", "pwm_legs"))
    built.pwm_outputs = PwmOutputs(
        outputs=tuple(
            PwmOutput(phase + 1, name, enabled=True, complementary=True, leg=leg)
            for phase, (name, leg) in enumerate(zip("UVW", SIX_STEP_FORWARD[0], strict=True))
        )
    )
    built.pwm_measurements = {one: PwmMeasurement(one, 0, 20_000) for one in (1, 2, 3)}
    built.pwm_changes = tuple(change for count in range(1, 14) for change in _step(count))
    return built


def test_a_commutation_and_a_phase_are_judged_over_one_window(
    inspector: ScriptedInspector,
) -> None:
    check = Expectations(inspector)
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD, at_least=13)
    check.pwm("U").takes_legs(PwmLeg.CHOP, PwmLeg.OFF, PwmLeg.LOW, PwmLeg.OFF)

    report = check.evaluate(for_seconds=0.02)

    assert report, report.summary


def test_a_motor_that_turns_the_other_way_fails(inspector: ScriptedInspector) -> None:
    check = Expectations(inspector)
    check.commutation("U", "V", "W").follows(SIX_STEP_BACKWARD)

    report = check.evaluate(for_seconds=0.02)

    assert not report
    assert "one step back" in report.summary


def test_one_round_of_the_table_is_what_a_window_has_to_hold(inspector: ScriptedInspector) -> None:
    inspector.pwm_changes = inspector.pwm_changes[:15]
    check = Expectations(inspector)
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD)

    report = check.evaluate(for_seconds=0.02)

    assert not report
    assert "6 commutations or more, saw 5 commutations in order" in report.summary


def test_a_change_beyond_the_window_does_not_count(inspector: ScriptedInspector) -> None:
    check = Expectations(inspector)
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD)

    report = check.evaluate(for_seconds=0.004)

    assert "saw 4 commutations in order" in report.summary


def test_lost_events_reach_the_checks(inspector: ScriptedInspector) -> None:
    inspector.lost_events = 4
    check = Expectations(inspector)
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD)

    report = check.evaluate(for_seconds=0.02)

    assert not report
    assert "not judged, changes may be missing, and 4 events" in report.summary


def test_a_clock_that_ran_on_before_the_window_leaves_its_start_unknown(
    inspector: ScriptedInspector, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The outputs were read at step 1; when the window began the motor was at step 3."""
    inspector.run = replace(inspector.run, clock_mode=ClockMode.PACED)
    inspector.pwm_changes = tuple(change for count in range(3, 14) for change in _step(count))
    asked: list[RunStatus] = []

    def run_state() -> RunStatus:
        inspector.run = replace(inspector.run, now_us=[0, 2_500, 20_000][min(len(asked), 2)])
        asked.append(inspector.run)
        return inspector.run

    monkeypatch.setattr(inspector, "run_state", run_state)
    check = Expectations(inspector)
    check.commutation("U", "V", "W").follows(SIX_STEP_FORWARD, at_least=10)

    report = check.evaluate(for_seconds=0.0)

    assert report, report.summary


def test_a_simulation_without_legs_refuses_the_window(inspector: ScriptedInspector) -> None:
    inspector.description = replace(inspector.description, capabilities=("pwm",))
    check = Expectations(inspector)
    check.pwm("U").takes_legs(PwmLeg.CHOP)

    with pytest.raises(SimulationRefusedError, match="CAPABILITY_PWM_LEGS"):
        check.evaluate(for_seconds=0.02)


def test_an_ordinary_expectation_asks_for_no_legs(inspector: ScriptedInspector) -> None:
    inspector.description = replace(inspector.description, capabilities=("pwm",))
    check = Expectations(inspector)
    check.pwm("U").stays_off()

    assert check.evaluate(for_seconds=0.02)


def test_no_commutation_at_all_is_nothing_to_ask_for(inspector: ScriptedInspector) -> None:
    with pytest.raises(ValueError, match="at_least must be 1 or more, not 0"):
        Expectations(inspector).commutation("U", "V", "W").follows(SIX_STEP_FORWARD, at_least=0)


def test_a_table_may_be_written_with_the_contract_s_words(inspector: ScriptedInspector) -> None:
    table = [[leg.value for leg in step] for step in SIX_STEP_FORWARD]
    check = Expectations(inspector)
    check.commutation("U", "V", "W").follows(table)  # type: ignore[arg-type]

    assert check.evaluate(for_seconds=0.02)
