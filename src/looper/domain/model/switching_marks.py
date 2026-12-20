"""What a switch network did, as the event stream records it (stage D).

Every change of a network is an event: an element commanded, a contact
closed or bouncing, a group of nets formed, a rule broken, the budget
crossed, a fault set. A window's checks judge these marks the way the
server judges a scenario's run: two nets are connected once a group holds
both, a rule is broken by a rule, timing or short mark, the budget by a
crossing upward.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from looper.domain.model.switching import ContactState, NetGroup, SwitchingFaultKind

#: Why a switching expectation cannot be judged without switch networks (srv's sentence).
NO_SWITCH_NETWORKS = (
    "this run has no switch network to judge: describe one in looper.toml [[switch_networks]]"
)

#: Every network, for a check of rules or budget.
EVERY_NETWORK = "*"


class SwitchingMarkKind(StrEnum):
    """What happened in a network."""

    UNSPECIFIED = "UNSPECIFIED"
    COMMAND = "COMMAND"
    CONTACT = "CONTACT"
    GROUP = "GROUP"
    RULE = "RULE"
    TIMING = "TIMING"
    SHORT = "SHORT"
    BUDGET = "BUDGET"
    FAULT = "FAULT"


#: The marks that break a network's rules, as the server's scenario judging counts them.
BREAKING_KINDS = frozenset(
    {SwitchingMarkKind.RULE, SwitchingMarkKind.TIMING, SwitchingMarkKind.SHORT}
)


@dataclass(frozen=True)
class SwitchingMark:
    """One switching event.

    Attributes:
        sim_us: When, in simulated microseconds.
        network: The network.
        kind: What happened.
        text: The server's sentence: ``K1.1 closed: IN1–OUT1``.
        element: The element, or a stage's channel, it is about.
        contact: The contact, from 1.
        commanded: COMMAND: commanded rather than released.
        contact_state: CONTACT: where the contact went.
        bounce: CONTACT: part of a bounce.
        group: GROUP and SHORT: the group as it stands now.
        rule: RULE and TIMING: the rule's text.
        budget_ma: BUDGET: the control current.
        budget_limit_ma: BUDGET: the limit it crossed.
        fault: FAULT: which fault.
        fault_set: FAULT: set rather than cleared.
        paused: The broken rule held the run.
        event_seq: Its number in the stream.
    """

    sim_us: int
    network: str
    kind: SwitchingMarkKind
    text: str = ""
    element: str = ""
    contact: int = 0
    commanded: bool = False
    contact_state: ContactState = ContactState.OPEN
    bounce: bool = False
    group: NetGroup | None = None
    rule: str = ""
    budget_ma: float = 0.0
    budget_limit_ma: float = 0.0
    fault: SwitchingFaultKind = SwitchingFaultKind.NONE
    fault_set: bool = False
    paused: bool = False
    event_seq: int = 0

    @property
    def breaks_a_rule(self) -> bool:
        """A rule, timing or short mark."""
        return self.kind in BREAKING_KINDS

    @property
    def crosses_the_budget_upward(self) -> bool:
        """A budget mark above its limit; the one that goes back under is no breach."""
        return self.kind is SwitchingMarkKind.BUDGET and self.budget_ma > self.budget_limit_ma


@dataclass(frozen=True)
class SwitchingRecord:
    """What the switch networks did over a window.

    Attributes:
        networks: The networks there are; None when the run has none to judge.
        start_us: Where the window starts.
        start_groups: The groups standing at the window's start, by network.
        marks: The window's switching events, oldest first.
    """

    networks: tuple[str, ...] | None = None
    start_us: int = 0
    start_groups: tuple[tuple[str, NetGroup], ...] = ()
    marks: tuple[SwitchingMark, ...] = field(default_factory=tuple)

    def connected_at(self, one: str, other: str) -> int | None:
        """When a group first held both nets, the window's start if one did then; None if never."""
        pair = {one, other}
        if any(pair <= set(group.nets) for _, group in self.start_groups):
            return self.start_us
        for mark in self.marks:
            if mark.kind is SwitchingMarkKind.GROUP and mark.group and pair <= set(mark.group.nets):
                return mark.sim_us
        return None

    def knows(self, network: str) -> bool:
        """Whether the run has that network; ``*`` is any."""
        return self.networks is not None and (network == EVERY_NETWORK or network in self.networks)

    def rule_breaks(self, network: str) -> tuple[SwitchingMark, ...]:
        """Every rule, timing or short mark of the network (``*``: of any)."""
        return tuple(mark for mark in self._of(network) if mark.breaks_a_rule)

    def budget_crossings(self, network: str) -> tuple[SwitchingMark, ...]:
        """Every crossing of a control budget upward in the network (``*``: in any)."""
        return tuple(mark for mark in self._of(network) if mark.crosses_the_budget_upward)

    def _of(self, network: str) -> tuple[SwitchingMark, ...]:
        if network == EVERY_NETWORK:
            return self.marks
        return tuple(mark for mark in self.marks if mark.network == network)
