"""A simulation's switch networks, from a test (circuit simulation, stage D, free).

``simulation.switching`` describes the networks of looper.toml, reads their
state now, asks whether two nets are connected, injects faults and reads
what the networks did from the event stream. A fault is the session's: it
lasts until cleared or, when asked, until the next restart, and only a
scenario writes one down. What a window should show is declared with
``simulation.expect().path(...)`` and its kin.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import replace

from looper.application.arguments import microseconds_of, whole_number
from looper.application.event_stream import EventStream
from looper.application.ports import Inspector
from looper.domain.model.switching import (
    SwitchingFault,
    SwitchingFaultKind,
    SwitchingPath,
    SwitchingState,
    SwitchNetwork,
)
from looper.domain.model.switching_marks import SwitchingMark

MICROSECONDS_PER_SECOND = 1_000_000

#: How a control stage's channel is written, as against an element: ``U7 ch 5``.
STAGE_CHANNEL_MARK = " ch "


class Switching:
    """The switch networks of the simulation."""

    def __init__(self, inspector: Inspector, events: EventStream) -> None:
        self._inspector = inspector
        self._events = events

    def describe(self) -> SwitchingState:
        """The networks as looper.toml describes them, with chains and the schematic's findings.

        Raises:
            SimulationRefusedError: If the server does not know switch networks.
        """
        return self._inspector.describe_switching()

    def observe(self) -> SwitchingState:
        """The networks with their state now: contacts, groups, findings, budget.

        Raises:
            SimulationRefusedError: If the server does not know switch networks.
        """
        return self._inspector.observe_switching()

    def network(self, name: str = "") -> SwitchNetwork:
        """One network's state now; without a name the only one there is.

        Raises:
            KeyError: If there is no such network, or no name and not exactly one.
        """
        return _one(self.observe(), name)

    def path(self, from_net: str, to_net: str, network: str = "") -> SwitchingPath:
        """Whether two nets are connected now and through which elements.

        Raises:
            KeyError: If there is no such network, or no name and not exactly one.
            SimulationRefusedError: If the server refuses; its sentence.
        """
        name = network or _one(self.describe(), "").name
        return self._inspector.query_switching_path(name, from_net, to_net)

    def set_fault(
        self,
        network: str,
        element: str,
        kind: SwitchingFaultKind | str,
        *,
        contact: int = 0,
        at_s: float | None = None,
        until_restart: bool = False,
    ) -> None:
        """Inject a fault into an element (``K12``) or a stage's channel (``U7 ch 5``).

        ``set_fault("SW1", "K12", "STUCK_CLOSED")`` welds K12's contacts now;
        `contact` picks one of them (from 1), `at_s` a simulated second.
        The fault lasts until `clear_fault`, or the next restart with
        `until_restart`.

        Raises:
            ValueError: If `kind` is no fault.
            SimulationRefusedError: If the network has no such element or
                stage; the message is the server's sentence.
        """
        fault = _fault(network, element, _kind(kind), contact, at_s)
        self._inspector.set_switching_fault(replace(fault, until_restart=until_restart))

    def clear_fault(
        self,
        network: str,
        element: str,
        kind: SwitchingFaultKind | str,
        *,
        contact: int = 0,
        at_s: float | None = None,
    ) -> None:
        """Clear a fault set before, now or at a simulated second.

        Raises:
            ValueError: If `kind` is no fault.
            SimulationRefusedError: If the network has no such element or stage.
        """
        fault = _fault(network, element, _kind(kind), contact, at_s)
        self._inspector.set_switching_fault(replace(fault, set=False))

    def events(self, since: int = 0) -> Iterator[SwitchingMark]:
        """Every recorded switching event from event number `since` on, oldest first.

        Raises:
            SimulationRefusedError: If another client cleared the recording
                while it was being read.
        """
        return self._events.switching_marks(since)


def _one(state: SwitchingState, name: str) -> SwitchNetwork:
    if name:
        return state.network(name)
    if len(state.networks) != 1:
        raise KeyError(
            f"name the switch network: there are {list(state.names)}"
            if state.networks
            else state.empty_text or "there is no switch network"
        )
    return state.networks[0]


def _kind(kind: SwitchingFaultKind | str) -> SwitchingFaultKind:
    try:
        named = SwitchingFaultKind(str(kind).upper())
    except ValueError:
        named = SwitchingFaultKind.NONE
    if named is SwitchingFaultKind.NONE:
        raise ValueError(
            f"{kind} is no fault: write STUCK_CLOSED, STUCK_OPEN, CONTROL_DEAD or BOUNCING"
        )
    return named


def _fault(
    network: str, element: str, kind: SwitchingFaultKind, contact: int, at_s: float | None
) -> SwitchingFault:
    """The fault to set; a name with `` ch `` is a stage's channel."""
    is_stage = STAGE_CHANNEL_MARK in element
    return SwitchingFault(
        network=network,
        kind=kind,
        element="" if is_stage else element,
        stage=element if is_stage else "",
        contact=whole_number("contact", contact),
        at_us=None if at_s is None else microseconds_of("at_s", at_s),
    )
