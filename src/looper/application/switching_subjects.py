"""What a test can expect of switch networks over a window (circuit simulation, stage D, free).

``check.path("IN1", "OUT1").connected()``, ``check.path("IN1", "IN2")
.never_connected()``, ``check.break_before_make("OUT*", min_gap_seconds=
0.0005)``, ``check.switching("SW1").no_rule_broken()`` and
``.within_budget()``. They are judged as the server judges a scenario's
run, over the window's switching events and the groups standing when it
began, which the window reads only when an expectation is about them.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from looper.application.arguments import microseconds_of
from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.checks.switching_checks import (
    BreakBeforeMake,
    NoRuleBroken,
    PathConnected,
    PathNeverConnected,
    WithinBudget,
)
from looper.domain.model.switching import SwitchingState
from looper.domain.model.switching_marks import EVERY_NETWORK, SwitchingMark, SwitchingRecord

if TYPE_CHECKING:
    from looper.application.expectations import Expectations

MICROSECONDS_PER_SECOND = 1_000_000

#: The capability, as `Description.capabilities` names it.
SWITCH_NETWORKS_CAPABILITY = "switch_networks"

#: Why a test cannot expect anything of switch networks on this server.
NO_SWITCHING = (
    "this server does not know switch networks (CAPABILITY_SWITCH_NETWORKS): "
    "run a looper-srv with stage D"
)


def _microseconds(seconds: float) -> int:
    return microseconds_of("seconds", seconds)


class PathExpectation:
    """What is expected of the path between two nets."""

    def __init__(self, expectations: Expectations, one: str, other: str) -> None:
        self._expectations = expectations
        self._nets = (one, other)
        expectations.reads_switching()

    def connected(self, within_seconds: float | None = None) -> Expectations:
        """Expect a group to hold both nets at some time, within so many seconds when given."""
        within_us = None if within_seconds is None else _microseconds(within_seconds)
        return self._expectations.add(PathConnected(*self._nets, within_us=within_us))

    def never_connected(self) -> Expectations:
        """Expect no group to hold both nets over the whole window."""
        return self._expectations.add(PathNeverConnected(*self._nets))


class SwitchingExpectation:
    """What is expected of one network's rules and budget; ``*`` for every network."""

    def __init__(self, expectations: Expectations, network: str = EVERY_NETWORK) -> None:
        self._expectations = expectations
        self._network = network
        expectations.reads_switching()

    def no_rule_broken(self) -> Expectations:
        """Expect no broken rule, timing rule or short: the server's ``rules_kept``."""
        return self._expectations.add(NoRuleBroken(self._network))

    def within_budget(self) -> Expectations:
        """Expect the control current never above its budget: the server's ``budget_kept``."""
        return self._expectations.add(WithinBudget(self._network))

    def break_before_make(self, nets: str, min_gap_seconds: float) -> Expectations:
        """Expect each net matching `nets` (``OUT*``) alone at least the gap between partners."""
        check = BreakBeforeMake(nets, _microseconds(min_gap_seconds), self._network)
        return self._expectations.add(check)


class SwitchingWindow:
    """The groups standing at a window's start, when an expectation is about switching."""

    def __init__(self, inspector: Inspector) -> None:
        self._inspector = inspector
        self._wanted = False
        self._start: SwitchingState | None = None
        self._start_us = 0

    def want(self) -> None:
        """Have the window read the networks at its start."""
        self._wanted = True

    def begin(self, start_us: int) -> None:
        """Read the networks as the window starts.

        Raises:
            SimulationRefusedError: If the server does not know switch networks.
        """
        if not self._wanted:
            return
        if SWITCH_NETWORKS_CAPABILITY not in self._inspector.describe().capabilities:
            raise SimulationRefusedError(NO_SWITCHING)
        self._start = self._inspector.observe_switching()
        self._start_us = start_us

    def observed(self, marks: tuple[SwitchingMark, ...]) -> dict[str, Any]:
        """The window's record for the `Observation`; nothing when no expectation wants it."""
        if self._start is None:
            return {}
        networks = self._start.names or None
        groups = tuple(
            (network.name, group) for network in self._start.networks for group in network.groups
        )
        record = SwitchingRecord(networks, self._start_us, groups, marks)
        return {"switching": record}
