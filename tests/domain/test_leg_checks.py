"""The checks of PWM legs: the states a phase takes, and a motor's commutation."""

from __future__ import annotations

import random
from collections.abc import Sequence
from dataclasses import replace

import pytest

from looper import SIX_STEP_BACKWARD, SIX_STEP_FORWARD, PwmLeg
from looper.domain.checks.leg_checks import CommutationFollows, TakesLegs
from looper.domain.model import Observation, ResetMark
from looper.domain.model.commutation import joint_states
from looper.domain.model.event_loss import EventLoss, RingCount
from looper.domain.model.pwm import PwmChange, PwmMeasurement, PwmOutput, PwmOutputs, PwmWindow

PHASES = ("U", "V", "W")
CHOP, LOW, OFF = PwmLeg.CHOP, PwmLeg.LOW, PwmLeg.OFF
#: A commutation every 833 us, at a nanosecond that is no whole millisecond.
STEP_NS = 833_000
FIRST_NS = 1_000_000


def _changes(steps: Sequence[tuple[PwmLeg, ...]], start: tuple[PwmLeg, ...]) -> list[PwmChange]:
    """One event per phase whose state changes, as the runtime sends them."""
    changes: list[PwmChange] = []
    held = start
    for count, step in enumerate(steps):
        since_ns = FIRST_NS + count * STEP_NS
        for phase, leg in enumerate(step):
            if leg is not held[phase]:
                changes.append(_change(phase + 1, leg, since_ns))
        held = step
    return changes


def _change(pwm_id: int, leg: PwmLeg, since_ns: int, enabled: bool = True) -> PwmChange:
    return PwmChange(pwm_id, since_ns // 1000, enabled, 0.4, 50_000, leg, since_ns)


def _observed(
    changes: Sequence[PwmChange],
    start: tuple[PwmLeg, ...] = SIX_STEP_FORWARD[0],
    enabled: bool = True,
    known: bool = True,
) -> Observation:
    outputs = tuple(
        PwmOutput(phase + 1, name, enabled=enabled, complementary=True, leg=start[phase])
        for phase, name in enumerate(PHASES)
    )
    windows = {
        output.name: PwmWindow(
            output,
            0,
            tuple(change for change in changes if change.pwm_id == output.pwm_id),
            PwmMeasurement(output.pwm_id, 0, 40_000),
            known,
        )
        for output in outputs
    }
    return Observation(
        (), (), (), 0.04, pwm_outputs=PwmOutputs(outputs=outputs), pwm_windows=windows
    )


def _turning(steps: Sequence[tuple[PwmLeg, ...]]) -> Observation:
    return _observed(_changes(steps[1:], steps[0]), steps[0])


def _forward(at_least: int = 6) -> CommutationFollows:
    return CommutationFollows(PHASES, SIX_STEP_FORWARD, at_least)


def test_the_tables_drive_one_phase_high_and_one_low_and_backward_is_forward_reversed() -> None:
    for table in (SIX_STEP_FORWARD, SIX_STEP_BACKWARD):
        assert {tuple(sorted(step)) for step in table} == {("chop", "low", "off")}
        assert len(set(table)) == 6
    turned = SIX_STEP_FORWARD[::-1]
    at = turned.index(SIX_STEP_BACKWARD[0])
    assert turned[at:] + turned[:at] == SIX_STEP_BACKWARD


def test_two_turns_forward_follow_the_table() -> None:
    outcome = _forward().evaluate(_turning(SIX_STEP_FORWARD * 2))

    assert outcome.line == (
        "ok    commutation of U, V, W: expected 6 steps in their order, 6 commutations or more, "
        "saw 11 commutations in order"
    )


@pytest.mark.parametrize("begins_at", range(6))
def test_a_window_may_begin_at_any_step(begins_at: int) -> None:
    steps = (SIX_STEP_FORWARD * 3)[begins_at : begins_at + 7]

    assert _forward().evaluate(_turning(steps)).met


def test_phases_that_change_at_one_moment_are_one_step_whatever_their_order() -> None:
    """All three phases of each commutation, the ones that keep their state too, shuffled."""
    changes = [
        _change(phase + 1, leg, FIRST_NS + count * STEP_NS)
        for count, step in enumerate((SIX_STEP_FORWARD * 2)[1:])
        for phase, leg in enumerate(step)
    ]
    shuffler = random.Random(7)  # noqa: S311
    for _ in range(20):
        shuffler.shuffle(changes)
        assert _forward().evaluate(_observed(changes)).met


def test_what_a_phase_was_for_no_time_at_all_is_no_state() -> None:
    at_ns = FIRST_NS
    windows = [
        PwmWindow(
            PwmOutput(1, "U", enabled=True, complementary=True, leg=CHOP),
            0,
            (_change(1, OFF, at_ns), _change(1, LOW, at_ns)),
            PwmMeasurement(1, 0, 10),
        )
    ]

    assert [state.legs for state in joint_states(windows)] == [(CHOP,), (LOW,)]


def test_one_nanosecond_apart_is_two_states() -> None:
    """Without the commutation event the phases of one step may change one after the other."""
    changes = [_change(2, OFF, FIRST_NS), _change(3, LOW, FIRST_NS + 1)]

    outcome = _forward(1).evaluate(_observed(changes))

    assert not outcome.met
    assert "no step of the table (U chop, V off, W off)" in outcome.observed
    assert "at 1 ms" in outcome.observed


def test_a_skipped_step_fails_and_names_the_step_the_time_and_what_was_expected() -> None:
    first, second, third, fourth = SIX_STEP_FORWARD[:4]

    outcome = _forward().evaluate(_turning([first, second, fourth, third]))

    assert not outcome.met
    assert outcome.observed == (
        "step 2 (U chop, V off, W low) followed at 1.833 ms by step 4 (U low, V chop, W off) "
        "– 1 step skipped, expected step 3 (U off, V chop, W low); "
        "commutations in order before it: 1"
    )


def test_a_step_back_in_a_turning_motor_fails_at_its_time() -> None:
    steps = [*SIX_STEP_FORWARD, SIX_STEP_FORWARD[4], *SIX_STEP_FORWARD]

    outcome = _forward().evaluate(_turning(steps))

    assert not outcome.met
    assert "followed at 5.165 ms by step 5" in outcome.observed
    assert "one step back, expected step 1 " in outcome.observed


def test_a_step_repeated_after_the_phases_floated_fails() -> None:
    steps = [*SIX_STEP_FORWARD, (OFF, OFF, OFF), SIX_STEP_FORWARD[5], *SIX_STEP_FORWARD]

    outcome = _forward().evaluate(_turning(steps))

    assert not outcome.met
    assert "step 6 (U off, V low, W chop) followed at 5.165 ms by no step" in outcome.observed
    assert "expected step 1 (U chop, V low, W off)" in outcome.observed


def test_backward_rotation_follows_its_own_table_and_not_the_forward_one() -> None:
    observed = _turning(SIX_STEP_BACKWARD * 2)

    assert CommutationFollows(PHASES, SIX_STEP_BACKWARD, 6).evaluate(observed).met
    outcome = _forward().evaluate(observed)
    assert not outcome.met
    assert "one step back" in outcome.observed


def test_phases_named_in_another_order_do_not_follow() -> None:
    swapped = CommutationFollows(("V", "U", "W"), SIX_STEP_FORWARD, 6)

    assert not swapped.evaluate(_turning(SIX_STEP_FORWARD * 2)).met


def test_a_motor_that_never_turned_fails() -> None:
    outcome = _forward().evaluate(_observed([]))

    assert (outcome.met, outcome.observed) == (False, "0 commutations in order")
    assert not _forward(1).evaluate(_observed([])).met


def test_a_motor_that_turned_less_than_asked_fails_with_how_far_it_came() -> None:
    outcome = _forward(7).evaluate(_turning([*SIX_STEP_FORWARD, SIX_STEP_FORWARD[0]]))

    assert (outcome.met, outcome.observed) == (False, "6 commutations in order")


def test_stopped_or_floating_phases_the_whole_window_fail() -> None:
    stopped = _forward(1).evaluate(_observed([], enabled=False))
    floating = _forward(1).evaluate(_observed([], start=(OFF, OFF, OFF)))

    assert (stopped.met, stopped.observed) == (False, "no phase driven in the window")
    assert (floating.met, floating.observed) == (False, "no phase driven in the window")


def test_the_motor_may_be_started_within_the_window() -> None:
    """Stopped, each phase is set at once; then all three are started at one moment."""
    changes = [_change(2, LOW, 500_000, enabled=False), _change(3, OFF, 500_000, enabled=False)]
    changes += [_change(phase + 1, leg, 600_000) for phase, leg in enumerate(SIX_STEP_FORWARD[0])]
    changes += _changes((SIX_STEP_FORWARD * 2)[1:], SIX_STEP_FORWARD[0])

    outcome = _forward(11).evaluate(_observed(changes, start=(CHOP, CHOP, CHOP), enabled=False))

    assert outcome.met, outcome.line


def test_a_motor_stopped_within_the_window_fails() -> None:
    changes = _changes((SIX_STEP_FORWARD * 2)[1:], SIX_STEP_FORWARD[0])
    changes += [_change(phase + 1, LOW, 20_000_000, enabled=False) for phase in range(3)]

    outcome = _forward().evaluate(_observed(changes))

    assert not outcome.met
    assert "followed at 20 ms by no step of the table (U off, V off, W off)" in outcome.observed


def test_a_change_of_the_duty_alone_is_no_step() -> None:
    steps = _changes((SIX_STEP_FORWARD * 2)[1:], SIX_STEP_FORWARD[0])
    duties = [_change(1, CHOP, FIRST_NS - 500_000), _change(3, OFF, FIRST_NS - 400_000)]

    outcome = _forward().evaluate(_observed([*duties, *steps]))

    assert outcome.met
    assert outcome.observed == "11 commutations in order"


def test_a_start_the_clock_ran_past_is_left_out_until_every_phase_has_reported() -> None:
    """The start says step 1, but the motor moved on to step 3 before the window began."""
    steps = (SIX_STEP_FORWARD * 3)[3:14]
    changes = _changes(steps, SIX_STEP_FORWARD[2])

    assert _forward().evaluate(_observed(changes, known=False)).met
    assert not _forward().evaluate(_observed(changes, known=True)).met


@pytest.mark.parametrize(
    "lost",
    [
        EventLoss(in_the_ring=3),
        EventLoss(in_the_ring=3, rings=(RingCount("pwm", 3, "PWM changes"),)),
        EventLoss(in_the_ring=5, rings=(RingCount("samples", 3, "analog samples"),)),
        EventLoss(by_the_client=3),
        EventLoss(by_retention=3),
    ],
)
def test_lost_events_that_may_be_changes_are_reported_and_never_pass(lost: EventLoss) -> None:
    observed = replace(_turning(SIX_STEP_FORWARD * 2), lost=lost)

    for check in (_forward(), TakesLegs("U", (CHOP, OFF, LOW))):
        outcome = check.evaluate(observed)
        assert not outcome.met
        assert outcome.observed.startswith("not judged, changes may be missing, and ")
        assert f"{lost.total} events the recording could not keep" in outcome.observed


def test_a_loss_counted_in_other_rings_is_named_and_does_not_fail() -> None:
    lost = EventLoss(in_the_ring=3, rings=(RingCount("samples", 3, "analog samples"),))

    outcome = _forward().evaluate(replace(_turning(SIX_STEP_FORWARD * 2), lost=lost))

    assert outcome.met
    assert "11 commutations in order, and 3 events the recording could not keep" in outcome.observed


def test_a_reset_within_the_window_is_not_judged() -> None:
    observed = replace(
        _turning(SIX_STEP_FORWARD * 2), resets=(ResetMark(5_000, "watchdog", life=1),)
    )

    outcome = _forward().evaluate(observed)

    assert not outcome.met
    assert outcome.observed == "not judged, the firmware was reset within the window (watchdog)"


def test_an_output_that_is_no_leg_and_one_not_listed_say_so() -> None:
    observed = _observed([])
    plain = replace(observed.pwm_windows["W"], start=PwmOutput(3, "W", enabled=True))
    observed = replace(observed, pwm_windows={**observed.pwm_windows, "W": plain})

    outcome = _forward().evaluate(observed)
    missing = TakesLegs("X", (CHOP,)).evaluate(observed)

    assert outcome.observed == "W is no PWM leg: it has no complementary = true in contract.toml"
    assert missing.observed == "no PWM output named 'X'; the contract lists U, V, W"
    assert not outcome.met and not missing.met


@pytest.mark.parametrize(
    ("phases", "table", "sentence"),
    [
        (("U",), ((CHOP,), (LOW,)), "two or more different phases"),
        (("U", "U"), ((CHOP, LOW), (LOW, CHOP)), "two or more different phases"),
        (("U", "V"), (), "two or more steps"),
        (("U", "V"), ((CHOP, LOW), (CHOP, LOW)), "each of them once"),
        (("U", "V"), ((CHOP, LOW), (LOW,)), "2 states, one per phase"),
        (("U", "V"), ((CHOP, LOW), (OFF, OFF)), "every phase floats"),
    ],
)
def test_a_table_that_names_no_order_is_refused(
    phases: tuple[str, ...], table: tuple[tuple[PwmLeg, ...], ...], sentence: str
) -> None:
    with pytest.raises(ValueError, match=sentence):
        CommutationFollows(phases, table, 1)


def test_a_leg_takes_its_states_one_straight_after_the_other() -> None:
    observed = _turning(SIX_STEP_FORWARD * 2)

    taken = TakesLegs("U", (OFF, LOW, OFF, CHOP)).evaluate(observed)
    gapped = TakesLegs("U", (CHOP, LOW)).evaluate(observed)

    assert taken.line == (
        "ok    U: expected off, low, off, chop, one straight after the other, "
        "saw taken from 1.833 ms"
    )
    assert not gapped.met
    assert gapped.observed == "only chop, off, low, off, chop, off, low, off"


def test_a_long_list_of_states_is_cut_short() -> None:
    outcome = TakesLegs("U", (PwmLeg.HIGH,)).evaluate(_turning(SIX_STEP_FORWARD * 6))

    assert outcome.observed.endswith("low, off and 12 more")


def test_the_state_a_window_begins_in_counts_and_a_stopped_leg_is_off() -> None:
    assert TakesLegs("U", (CHOP,)).evaluate(_observed([])).met
    assert TakesLegs("U", (OFF,)).evaluate(_observed([], enabled=False)).met
    assert not TakesLegs("U", (CHOP,)).evaluate(_observed([], enabled=False)).met


def test_a_sequence_no_leg_could_take_is_refused() -> None:
    with pytest.raises(ValueError, match="at least one state"):
        TakesLegs("U", ())
    with pytest.raises(ValueError, match="two equal states in a row"):
        TakesLegs("U", (CHOP, CHOP))
