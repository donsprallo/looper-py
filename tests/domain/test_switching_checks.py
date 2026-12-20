"""The checks of a switch network over a window, and what their failures say (stage D).

The marks here are made by hand, each history small enough to follow; the
recorded stream of the switch matrix, judged against the runtime's own
rule, is in tests/infrastructure/test_switching_fixture.py.
"""

from __future__ import annotations

from looper.domain.checks.switching_checks import (
    BreakBeforeMake,
    NoRuleBroken,
    PathConnected,
    PathNeverConnected,
    WithinBudget,
    time_text,
)
from looper.domain.model import Observation
from looper.domain.model.break_before_make import gap_breaks, matches
from looper.domain.model.switching import NetGroup
from looper.domain.model.switching_marks import (
    NO_SWITCH_NETWORKS,
    SwitchingMark,
    SwitchingMarkKind,
    SwitchingRecord,
)

GROUP = SwitchingMarkKind.GROUP


def group(at_us: int, *nets: str, network: str = "SW1") -> SwitchingMark:
    """A group mark: these nets stand together (or one alone) from `at_us`."""
    return SwitchingMark(at_us, network, GROUP, group=NetGroup(nets))


def record(*marks: SwitchingMark, start_groups: tuple[NetGroup, ...] = ()) -> SwitchingRecord:
    """The marks of a window over SW1 from 0."""
    return SwitchingRecord(("SW1",), 0, tuple(("SW1", one) for one in start_groups), marks)


def observed(switching: SwitchingRecord | None) -> Observation:
    """A window that saw only the switch networks."""
    return Observation(
        samples=(), exchanges=(), timings=(), elapsed_seconds=0.05, switching=switching
    )


#: K1 joins IN1 to OUT1 at 10 ms and bounces twice; it releases at 20 ms; K5 joins IN2 at 21 ms.
CLEAN_SWAP = record(
    group(10_000, "IN1", "OUT1"),
    group(10_100, "IN1"),
    group(10_100, "OUT1"),
    group(10_200, "IN1", "OUT1"),
    group(20_000, "IN1"),
    group(20_000, "OUT1"),
    group(21_000, "IN2", "OUT1"),
)


def test_a_path_is_connected_from_the_first_group_that_holds_both_nets() -> None:
    outcome = PathConnected("OUT1", "IN1").evaluate(observed(CLEAN_SWAP))

    assert outcome.met and outcome.observed == "connected at 10 ms"


def test_a_path_too_late_for_its_limit_is_not_met() -> None:
    outcome = PathConnected("IN2", "OUT1", within_us=5_000).evaluate(observed(CLEAN_SWAP))

    assert not outcome.met
    assert outcome.expected == "connected within 5 ms"
    assert outcome.observed == "connected after 21 ms (at 21 ms)"


def test_a_path_standing_when_the_window_began_counts_from_its_start() -> None:
    welded = SwitchingRecord(("SW1",), 7_000, (("SW1", NetGroup(("IN3", "OUT4"))),), ())

    assert welded.connected_at("OUT4", "IN3") == 7_000
    standing = PathConnected("IN3", "OUT4", within_us=0).evaluate(observed(welded))
    assert standing.met
    assert standing.observed == "connected after 0 µs (at 7 ms)", "the limit counts from the start"


def test_two_nets_never_joined_keep_the_never_connected_path() -> None:
    kept = PathNeverConnected("IN1", "IN2").evaluate(observed(CLEAN_SWAP))
    broken = PathNeverConnected("IN1", "IN2").evaluate(
        observed(record(group(40_000, "IN1", "OUT1", "IN2")))
    )

    assert kept.met and kept.observed == "never connected"
    assert not broken.met and broken.observed == "connected at 40 ms"


def test_a_swap_with_a_long_enough_gap_and_a_bounce_keeps_break_before_make() -> None:
    assert gap_breaks(CLEAN_SWAP, "OUT*", 500) == ()
    assert BreakBeforeMake("OUT*", 500).evaluate(observed(CLEAN_SWAP)).met


def test_a_gap_too_short_breaks_break_before_make_with_the_gap_it_had() -> None:
    hurried = record(
        group(10_000, "IN1", "OUT1"), group(20_000, "OUT1"), group(20_200, "IN2", "OUT1")
    )

    outcome = BreakBeforeMake("OUT*", 500).evaluate(observed(hurried))

    assert [(one.net, one.at_us, one.gap_us) for one in gap_breaks(hurried, "OUT*", 500)] == [
        ("OUT1", 20_200, 200)
    ]
    assert not outcome.met
    assert outcome.observed == "1 time(s), first at 20.2 ms: OUT1 changed partners 200 µs apart"


def test_an_overlap_breaks_it_whatever_the_gap() -> None:
    overlap = record(group(10_000, "IN1", "OUT1"), group(40_000, "IN1", "OUT1", "IN2"))

    assert [(one.net, one.gap_us) for one in gap_breaks(overlap, "OUT1", 0)] == [("OUT1", 0)]


def test_a_bounce_back_to_the_same_partners_breaks_nothing() -> None:
    bouncing = record(
        group(10_000, "IN1", "OUT1"), group(10_010, "OUT1"), group(10_020, "IN1", "OUT1")
    )

    assert gap_breaks(bouncing, "OUT*", 500) == ()


def test_a_bounce_of_the_old_partner_after_the_new_one_shortens_the_gap() -> None:
    late_bounce = record(
        group(10_000, "IN1", "OUT1"),
        group(20_000, "OUT1"),
        group(20_400, "IN1", "OUT1"),
        group(20_410, "OUT1"),
        group(20_800, "IN2", "OUT1"),
    )

    assert [(one.at_us, one.gap_us) for one in gap_breaks(late_bounce, "OUT*", 500)] == [
        (20_800, 390)
    ]


def test_the_first_partners_of_a_net_alone_at_the_start_break_nothing() -> None:
    assert gap_breaks(record(group(1, "IN2", "OUT1")), "OUT*", 500) == ()


def test_a_net_connected_at_the_start_breaks_it_when_it_takes_new_partners_at_once() -> None:
    swapped = record(group(5_000, "IN3", "OUT4", "MEAS"), start_groups=(NetGroup(("IN3", "OUT4")),))

    assert [(one.net, one.at_us) for one in gap_breaks(swapped, "OUT*", 500)] == [("OUT4", 5_000)]


def test_only_the_nets_and_the_network_asked_for_are_judged() -> None:
    other = record(
        group(10_000, "IN1", "OUT1", network="SW2"),
        group(10_050, "IN1", "OUT1", "IN2", network="SW2"),
    )

    assert gap_breaks(other, "OUT*", 500, network="SW1") == ()
    assert gap_breaks(other, "COM*", 500) == ()
    assert len(gap_breaks(other, "out*", 500)) == 1


def test_groups_of_one_instant_are_judged_once_they_have_settled() -> None:
    at_once = record(group(10_000, "IN1", "OUT1"), group(10_000, "IN1", "OUT1", "IN2"))

    assert gap_breaks(at_once, "OUT*", 500) == ()


def test_a_pattern_matches_as_the_server_s_does() -> None:
    assert matches("OUT*", "out12")
    assert matches("*1", "IN1") and not matches("*1", "IN12")
    assert matches("K*.*", "K3.7") and not matches("K", "K3")


def test_a_broken_rule_and_a_budget_crossed_upward_are_counted_by_network() -> None:
    rule = SwitchingMark(43_250, "SW1", SwitchingMarkKind.RULE, text="Source and return")
    short = SwitchingMark(43_250, "SW1", SwitchingMarkKind.SHORT, text="Short")
    back = SwitchingMark(9, "SW1", SwitchingMarkKind.BUDGET, budget_ma=20, budget_limit_ma=500)
    over = SwitchingMark(8, "SW2", SwitchingMarkKind.BUDGET, budget_ma=600, budget_limit_ma=500)
    window = SwitchingRecord(("SW1", "SW2"), 0, (), (over, back, rule, short))

    rules = NoRuleBroken("SW1").evaluate(observed(window))
    budget = WithinBudget("SW1").evaluate(observed(window))
    every_budget = WithinBudget().evaluate(observed(window))

    assert not rules.met
    assert rules.observed == "2 time(s), first at 43.25 ms: Source and return"
    assert budget.met and budget.observed == "none"
    assert not every_budget.met
    assert NoRuleBroken("SW2").evaluate(observed(window)).met


def test_without_switch_networks_nothing_is_met_and_the_sentence_says_why() -> None:
    nothing = Observation(samples=(), exchanges=(), timings=(), elapsed_seconds=0.0)

    for check in (
        PathConnected("IN1", "OUT1"),
        PathNeverConnected("IN1", "IN2"),
        BreakBeforeMake("OUT*", 500),
        NoRuleBroken(),
        WithinBudget(),
    ):
        outcome = check.evaluate(nothing)
        assert not outcome.met and outcome.observed == NO_SWITCH_NETWORKS


def test_a_network_the_run_does_not_have_is_named() -> None:
    outcome = NoRuleBroken("SW9").evaluate(observed(CLEAN_SWAP))

    assert not outcome.met
    assert outcome.observed == "this run has no switch network called SW9"


def test_times_read_as_the_server_s_report_writes_them() -> None:
    assert [time_text(at_us) for at_us in (0, 999, 13_250, 1_500_000)] == [
        "0 µs",
        "999 µs",
        "13.25 ms",
        "1.5 s",
    ]
