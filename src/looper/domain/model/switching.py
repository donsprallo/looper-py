"""A switch network as the server shows it (circuit simulation, stage D).

A network is relays, channels of analog switches and multiplexers -- the
server calls each of them an element -- whose contacts join nets. Every
sentence here (a chain, a fault's name, the budget) is the server's; this
library only carries it.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class SwitchingFaultKind(StrEnum):
    """A fault of an element or of a control stage's channel, injected for a test."""

    NONE = "NONE"
    STUCK_CLOSED = "STUCK_CLOSED"
    STUCK_OPEN = "STUCK_OPEN"
    CONTROL_DEAD = "CONTROL_DEAD"
    BOUNCING = "BOUNCING"


class ContactForm(StrEnum):
    """Normally open, normally closed, or a changeover (common, NO and NC)."""

    UNSPECIFIED = "UNSPECIFIED"
    NO = "NO"
    NC = "NC"
    CO = "CO"


class ContactState(StrEnum):
    """Where a contact stands; a changeover counts as closed when common meets NO."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"
    MOVING = "MOVING"
    BOUNCING = "BOUNCING"


@dataclass(frozen=True)
class Contact:
    """One contact of an element.

    Attributes:
        contact: Its number, from 1.
        form: NO, NC or CO.
        nets: Two for NO and NC; common, NO and NC for a changeover.
        state: Where it stands now.
        since_us: Since when, in simulated microseconds.
        state_text: The server's ``closed since 1.204 s``.
    """

    contact: int
    form: ContactForm
    nets: tuple[str, ...]
    state: ContactState
    since_us: int = 0
    state_text: str = ""


@dataclass(frozen=True)
class SwitchElement:
    """A relay, a switch channel or one channel of a multiplexer (``U8 S3``).

    Attributes:
        reference: ``K3``, ``U8 S3``.
        kind_text: From its profile: ``Signal relay``.
        commanded: Whether its control asks it to switch now.
        control_current: Whether its control draws current now.
        contacts: Its contacts, numbered from 1.
        fault: The fault injected into it, NONE without one.
        fault_text: The profile's name of that fault: ``Stuck closed · Contact welded``.
        chain_text: How its control is reached: ``PB2 → U4 GPA6 → U7 ch 7 → K3.7``.
        described_in_text: ``looper.toml:42`` or ``catalogue``.
        timing_text: ``operate 3 ms · release 3 ms · bounce 0.4 ms``.
        operations: Its switching cycles so far.
    """

    reference: str
    kind_text: str = ""
    commanded: bool = False
    control_current: bool = False
    contacts: tuple[Contact, ...] = ()
    fault: SwitchingFaultKind = SwitchingFaultKind.NONE
    fault_text: str = ""
    chain_text: str = ""
    described_in_text: str = ""
    timing_text: str = ""
    operations: int = 0


@dataclass(frozen=True)
class NetGroup:
    """Nets connected now, all of them.

    Attributes:
        nets: The members.
        group_id: Stable while the group stands.
        driver_text: ``driven by SRC_A (high)``; empty when nothing drives it.
        shorted: Two drivers of different levels.
    """

    nets: tuple[str, ...]
    group_id: int = 0
    driver_text: str = ""
    shorted: bool = False


@dataclass(frozen=True)
class SwitchingFinding:
    """A rule broken, a short, the budget, or a static finding of the schematic.

    Attributes:
        kind: ``rule``, ``timing_rule``, ``short``, ``budget`` or ``schematic``.
        text: The server's sentence.
        at_us: When it happened; 0 for a static finding.
        rule: The rule's text, for a rule.
        elements: The elements it is about.
    """

    kind: str
    text: str
    at_us: int = 0
    rule: str = ""
    elements: tuple[str, ...] = ()


@dataclass(frozen=True)
class SwitchNetwork:
    """One switch network of looper.toml, with its state when it was read.

    Attributes:
        name: ``SW1``.
        summary_text: ``8 × 4 · 40 elements · driven by U4–U7 ULN2803``.
        rows: The grid's rows; empty without a grid.
        columns: The grid's columns.
        elements: Every element.
        groups: The nets connected now.
        findings: Rules broken, shorts, the budget, the schematic's findings.
        budget_text: ``2 on · 21.1 mA of 500 mA``.
        budget_ma: The control current now.
        budget_limit_ma: The supply's budget.
        not_mapped: Parts without a profile.
    """

    name: str
    summary_text: str = ""
    rows: tuple[str, ...] = ()
    columns: tuple[str, ...] = ()
    elements: tuple[SwitchElement, ...] = ()
    groups: tuple[NetGroup, ...] = ()
    findings: tuple[SwitchingFinding, ...] = ()
    budget_text: str = ""
    budget_ma: float = 0.0
    budget_limit_ma: float = 0.0
    not_mapped: tuple[SwitchElement, ...] = ()

    def element(self, reference: str) -> SwitchElement:
        """The element of that reference, ``K1`` or ``U8 S3``.

        Raises:
            KeyError: If the network has no such element.
        """
        for element in self.elements:
            if element.reference == reference:
                return element
        raise KeyError(f"{self.name} has no element {reference!r}")


@dataclass(frozen=True)
class SwitchingState:
    """Every switch network of the project, as read at one simulated time.

    Attributes:
        networks: The networks of looper.toml.
        empty_text: Without networks, the server's sentence on how to describe one.
        sim_us: When the state was read; 0 without a simulation.
    """

    networks: tuple[SwitchNetwork, ...] = ()
    empty_text: str = ""
    sim_us: int = 0

    @property
    def names(self) -> tuple[str, ...]:
        """The networks' names."""
        return tuple(network.name for network in self.networks)

    def network(self, name: str) -> SwitchNetwork:
        """The network of that name.

        Raises:
            KeyError: If there is no such network; the message lists the ones there are.
        """
        for network in self.networks:
            if network.name == name:
                return network
        raise KeyError(f"there is no switch network {name!r}; there are {list(self.names)}")


@dataclass(frozen=True)
class SwitchingPath:
    """Whether two nets are connected now, and through what.

    Attributes:
        connected: Whether they are.
        text: ``IN3 → K12.1 → OUT7``; or the server's reason why not.
        through: The elements on the way.
    """

    connected: bool
    text: str = ""
    through: tuple[str, ...] = ()


@dataclass(frozen=True)
class SwitchingFault:
    """A fault to set or clear in one network.

    Attributes:
        network: The network.
        kind: What fails.
        element: The element, ``K12``; empty when a stage's channel fails.
        stage: Instead of an element, a control stage's channel: ``U7 ch 5``.
        contact: Which contact, from 1; 0 for every one.
        set: False to clear it.
        at_us: When it takes effect, in simulated microseconds; None for now.
        until_restart: Kept until a restart rather than until cleared.
    """

    network: str
    kind: SwitchingFaultKind
    element: str = ""
    stage: str = ""
    contact: int = 0
    set: bool = True
    at_us: int | None = None
    until_restart: bool = False
