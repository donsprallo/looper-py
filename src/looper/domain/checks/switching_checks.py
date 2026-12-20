"""What a test can expect of a switch network over a window (stage D, free).

The judgements are the server's for a scenario's run: two nets are
connected once a group holds both; rules are kept while no rule, timing or
short mark comes; the budget while no crossing upward comes. Break before
make with a gap of the test's own is judged over the groups as the runtime
judges its rule. A window without switch networks is not met, with the
sentence that says so.
"""

from __future__ import annotations

from looper.domain.checks.check import Check
from looper.domain.model import Observation, Outcome
from looper.domain.model.break_before_make import gap_breaks
from looper.domain.model.switching_marks import (
    EVERY_NETWORK,
    NO_SWITCH_NETWORKS,
    SwitchingMark,
    SwitchingRecord,
)

MICROSECONDS_PER_MILLISECOND = 1_000


def time_text(at_us: int) -> str:
    """``13.25 ms``, ``0 µs``, ``1.5 s``: a simulated time as a reader takes it in."""
    if at_us < MICROSECONDS_PER_MILLISECOND:
        return f"{at_us} µs"
    if at_us < 1_000_000:
        return f"{at_us / MICROSECONDS_PER_MILLISECOND:g} ms"
    return f"{at_us / 1_000_000:g} s"


def _network_text(network: str) -> str:
    return "every switch network" if network == EVERY_NETWORK else network


def _record(observed: Observation) -> SwitchingRecord:
    return observed.switching or SwitchingRecord()


class PathConnected(Check):
    """Two nets connected at some time in the window, and soon enough when a limit is given."""

    def __init__(self, one: str, other: str, within_us: int | None = None) -> None:
        self._nets = (one, other)
        self._within_us = within_us

    def evaluate(self, observed: Observation) -> Outcome:
        """Met once a group held both nets, by the limit when there is one."""
        subject = f"path {self._nets[0]}–{self._nets[1]}"
        record = _record(observed)
        expected = "connected"
        if self._within_us is not None:
            expected = f"connected within {time_text(self._within_us)}"
        if record.networks is None:
            return Outcome(subject, expected, NO_SWITCH_NETWORKS, met=False)
        at_us = record.connected_at(*self._nets)
        if at_us is None:
            return Outcome(subject, expected, "never connected", met=False)
        if self._within_us is None:
            return Outcome(subject, expected, f"connected at {time_text(at_us)}", met=True)
        after_us = max(at_us - record.start_us, 0)
        seen = f"connected after {time_text(after_us)} (at {time_text(at_us)})"
        return Outcome(subject, expected, seen, met=after_us <= self._within_us)


class PathNeverConnected(Check):
    """Two nets never in one group over the window."""

    def __init__(self, one: str, other: str) -> None:
        self._nets = (one, other)

    def evaluate(self, observed: Observation) -> Outcome:
        """Met while no group held both nets."""
        subject = f"path {self._nets[0]}–{self._nets[1]}"
        record = _record(observed)
        if record.networks is None:
            return Outcome(subject, "never connected", NO_SWITCH_NETWORKS, met=False)
        at_us = record.connected_at(*self._nets)
        if at_us is None:
            return Outcome(subject, "never connected", "never connected", met=True)
        return Outcome(subject, "never connected", f"connected at {time_text(at_us)}", met=False)


class BreakBeforeMake(Check):
    """Each net of a pattern alone for at least a gap between two sets of partners."""

    def __init__(self, pattern: str, min_gap_us: int, network: str = EVERY_NETWORK) -> None:
        self._pattern = pattern
        self._min_gap_us = min_gap_us
        self._network = network

    def evaluate(self, observed: Observation) -> Outcome:
        """Met while no net of the pattern changed partners sooner."""
        subject = f"break before make on {self._pattern}"
        expected = f"a gap of at least {time_text(self._min_gap_us)}"
        record = _record(observed)
        if not record.knows(self._network):
            return Outcome(subject, expected, _unknown(record, self._network), met=False)
        breaks = gap_breaks(record, self._pattern, self._min_gap_us, self._network)
        if not breaks:
            return Outcome(subject, expected, "none broken", met=True)
        first = breaks[0]
        seen = (
            f"{len(breaks)} time(s), first at {time_text(first.at_us)}: "
            f"{first.net} changed partners {time_text(first.gap_us)} apart"
        )
        return Outcome(subject, expected, seen, met=False)


class NoRuleBroken(Check):
    """No rule, timing rule or short of the network over the window."""

    def __init__(self, network: str = EVERY_NETWORK) -> None:
        self._network = network

    def evaluate(self, observed: Observation) -> Outcome:
        """Met while the network broke none of its rules."""
        subject = f"rules of {_network_text(self._network)}"
        record = _record(observed)
        if not record.knows(self._network):
            return Outcome(subject, "no rule broken", _unknown(record, self._network), met=False)
        breaks = record.rule_breaks(self._network)
        return Outcome(subject, "no rule broken", _breaks_text(breaks), met=not breaks)


class WithinBudget(Check):
    """The network's control current never above its budget over the window."""

    def __init__(self, network: str = EVERY_NETWORK) -> None:
        self._network = network

    def evaluate(self, observed: Observation) -> Outcome:
        """Met while no budget was crossed upward."""
        subject = f"budget of {_network_text(self._network)}"
        record = _record(observed)
        if not record.knows(self._network):
            return Outcome(subject, "within budget", _unknown(record, self._network), met=False)
        crossings = record.budget_crossings(self._network)
        return Outcome(subject, "within budget", _breaks_text(crossings), met=not crossings)


def _unknown(record: SwitchingRecord, network: str) -> str:
    if record.networks is None:
        return NO_SWITCH_NETWORKS
    return f"this run has no switch network called {network}"


def _breaks_text(breaks: tuple[SwitchingMark, ...]) -> str:
    """``none``, or how many with the first one's time and sentence, as the server's report."""
    if not breaks:
        return "none"
    first = breaks[0]
    return f"{len(breaks)} time(s), first at {time_text(first.sim_us)}: {first.text}"
