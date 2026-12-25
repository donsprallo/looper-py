"""The builder steps of a signal graph's event half, apart from its signal half.

`SignalGraph` takes these steps on; each returns a new graph with one more
block, link or group. An action given ``after=`` is linked to that block's
``fires`` output at once.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Self

from looper.domain.model.chain_blocks import (
    BusReply,
    BusSend,
    ChainGroup,
    Counter,
    Delay,
    EventBlock,
    EventLink,
    Hold,
    Logic,
    Mark,
    SetPin,
    Threshold,
    WhileWaiting,
)
from looper.domain.model.chain_scenarios import (
    Fault,
    GroupDo,
    RaiseInterrupt,
    ResetFirmware,
    SampleAction,
    Sequence,
    SwitchGroup,
    SwitchSignal,
)
from looper.domain.model.content_conditions import (
    AnalogCondition,
    ExchangeCondition,
    SequenceCondition,
)
from looper.domain.model.event_conditions import Interrupt, ResetSeen
from looper.domain.model.leg_conditions import LegPattern
from looper.domain.model.triggers import (
    BusReceived,
    BusTimeout,
    Clock,
    Edge,
    EdgeWhile,
    Pattern,
    Quiet,
    Start,
    TriggerCondition,
    Value,
    Width,
)

#: The block kind of each condition, by the contract's name.
CONDITION_KINDS: dict[type, str] = {
    Edge: "pin_edge",
    EdgeWhile: "pin_edge",
    Pattern: "pin_pattern",
    Width: "pulse_width",
    Quiet: "quiet",
    Value: "variable_value",
    BusReceived: "bus_received",
    BusTimeout: "bus_timeout",
    Clock: "clock",
    Start: "start",
    Interrupt: "interrupt",
    ResetSeen: "reset_seen",
    ExchangeCondition: "bus_received",
    AnalogCondition: "analog",
    SequenceCondition: "sequence",
    # No block of its own: the server refuses it in a chain, and says why.
    LegPattern: "pin_pattern",
}

#: The logic blocks without settings, by the contract's name.
PLAIN_LOGIC = frozenset({"once", "and", "or", "gate"})

#: The output a condition or an And says its state on.
HOLDS = 1


class ChainBuilding:
    """Builder steps for conditions, actions, links and groups."""

    event_blocks: tuple[EventBlock, ...]
    event_links: tuple[EventLink, ...]
    groups: tuple[ChainGroup, ...]

    def when(
        self, key: str, condition: TriggerCondition, group: str = "", min_gap_us: int = 0
    ) -> Self:
        """Add a condition: it fires at the simulated instant it becomes true."""
        kind = CONDITION_KINDS[type(condition)]
        return self._with_block(EventBlock(key, kind, condition, group, min_gap_us), "")

    def threshold(self, key: str, threshold: Threshold, group: str = "") -> Self:
        """Add a threshold on a signal node: it fires when the signal goes beyond its level."""
        return self._with_block(EventBlock(key, "threshold", threshold, group), "")

    def delay(
        self,
        key: str,
        delay_us: int,
        after: str = "",
        group: str = "",
        while_waiting: WhileWaiting = WhileWaiting.QUEUED,
    ) -> Self:
        """Add a delay: each event goes on `delay_us` later."""
        return self._with_block(
            EventBlock(key, "delay", Delay(delay_us, while_waiting), group), after
        )

    def counter(
        self, key: str, n: int, after: str = "", group: str = "", only_nth: bool = False
    ) -> Self:
        """Add a counter: every n-th event goes on, or only the n-th."""
        return self._with_block(EventBlock(key, "counter", Counter(n, only_nth), group), after)

    def once(self, key: str, after: str = "", group: str = "") -> Self:
        """Add a once: the first event goes on, no more until the chain is switched on again."""
        return self.logic(key, "once", after, group)

    def any_of(self, key: str, *sources: str, group: str = "") -> Self:
        """Add an Or: an event from any of the sources goes on."""
        graph = self._with_block(EventBlock(key, "or", Logic("or"), group), "")
        for port, source in enumerate(sources):
            graph = graph.link(source, key, to_port=port)
        return graph

    def all_of(self, key: str, *holding: str, group: str = "") -> Self:
        """Add an And of the states of `holding`: it fires when all begin to hold."""
        graph = self._with_block(EventBlock(key, "and", Logic("and"), group), "")
        for port, source in enumerate(holding):
            graph = graph.link(source, key, from_port=HOLDS, to_port=port)
        return graph

    def gate(self, key: str, after: str, open_while: str, group: str = "") -> Self:
        """Add a gate: events of `after` go on only while the state of `open_while` holds."""
        graph = self._with_block(EventBlock(key, "gate", Logic("gate"), group), after)
        return graph.link(open_while, key, from_port=HOLDS, to_port=1)

    def logic(self, key: str, kind: str, after: str = "", group: str = "") -> Self:
        """Add a logic block without settings by its kind: ``once``, ``and``, ``or``, ``gate``.

        Raises:
            ValueError: For any other kind.
        """
        if kind not in PLAIN_LOGIC:
            raise ValueError(f"{kind!r} is not a logic block without settings")
        return self._with_block(EventBlock(key, kind, Logic(kind), group), after)

    def sequence(self, key: str, sequence: Sequence, after: str = "", group: str = "") -> Self:
        """Add a Sequence (looper Pro): its steps one after the other, from its start input."""
        return self._with_block(EventBlock(key, "sequence", sequence, group), after)

    def switch_signal(
        self, key: str, switch: SwitchSignal, after: str = "", group: str = ""
    ) -> Self:
        """Add a Switch signal: a generator or value node of the graph, or an input held."""
        return self._with_block(EventBlock(key, "switch_signal", switch, group), after)

    def switch_group(
        self, key: str, group_key: str, do: str = "off", after: str = "", group: str = ""
    ) -> Self:
        """Add a Switch group: `group_key` ``off``, ``on`` or ``toggle`` at the event's µs.

        It switches the group's signal blocks and chain blocks together, as
        `Simulation.switch_group` would; a chain may switch its own group off.

        Raises:
            ValueError: If `do` is none of ``off``, ``on`` and ``toggle``.
        """
        switch = SwitchGroup(group_key, GroupDo(do))
        return self._with_block(EventBlock(key, "switch_group", switch, group), after)

    def sample(self, key: str, node_key: str, after: str = "", group: str = "") -> Self:
        """Add a Sample: the sample and hold node `node_key` samples at the event's µs.

        The node is one whose mode is ``SampleMode.EVENT`` (see
        `SignalGraph.sample_hold`); a Sample naming any other is a problem
        of the graph's check and is not installed.
        """
        return self._with_block(EventBlock(key, "sample", SampleAction(node_key), group), after)

    def inject_fault(self, key: str, fault: Fault, after: str = "", group: str = "") -> Self:
        """Add an Inject fault (looper Pro): a sensor, CAN messages, or the power."""
        return self._with_block(EventBlock(key, "inject_fault", fault, group), after)

    def raise_interrupt(self, key: str, source_id: int, after: str = "", group: str = "") -> Self:
        """Add a Pend interrupt: the source becomes pending, as its peripheral would make it."""
        raised = RaiseInterrupt(source_id)
        return self._with_block(EventBlock(key, "raise_interrupt", raised, group), after)

    def reset_firmware(self, key: str, cause: int = 4, after: str = "", group: str = "") -> Self:
        """Add a Reset: 4 as the reset pin would, 1 a power-on, 5 a brown-out."""
        reset = ResetFirmware(cause)
        return self._with_block(EventBlock(key, "reset_firmware", reset, group), after)

    def send(self, key: str, message: BusSend, after: str = "", group: str = "") -> Self:
        """Add a bus send: fixed bytes on a CAN or UART bus."""
        return self._with_block(EventBlock(key, "bus_send", message, group), after)

    def reply(self, key: str, answer: BusReply, after: str = "", group: str = "") -> Self:
        """Add a bus reply: answers the message a Bus received fired on (looper Pro)."""
        return self._with_block(EventBlock(key, "bus_reply", answer, group), after)

    def set_pin(self, key: str, action: SetPin, after: str = "", group: str = "") -> Self:
        """Add a Set pin: an input set high or low, or pressed for a time."""
        return self._with_block(EventBlock(key, "set_pin", action, group), after)

    def mark(self, key: str, text: str, after: str = "", group: str = "") -> Self:
        """Add a marker with a text on Logic's ruler."""
        return self._with_block(EventBlock(key, "mark", Mark(text), group), after)

    def hold(self, key: str, after_us: int = 0, after: str = "", group: str = "") -> Self:
        """Add a halt: the simulation halts `after_us` after the event."""
        return self._with_block(EventBlock(key, "hold", Hold(after_us), group), after)

    def link(self, from_node: str, to_node: str, from_port: int = 0, to_port: int = 0) -> Self:
        """Pass the events of one block's output to another block's input."""
        link = EventLink(from_node, to_node, from_port, to_port)
        return replace(self, event_links=(*self.event_links, link))  # type: ignore[type-var]

    def group(self, key: str, name: str, enabled: bool = True) -> Self:
        """Name a group: a chain with a switch; blocks join it by its key."""
        return replace(self, groups=(*self.groups, ChainGroup(key, name, enabled)))  # type: ignore[type-var]

    def _with_block(self, block: EventBlock, after: str) -> Self:
        graph = replace(self, event_blocks=(*self.event_blocks, block))  # type: ignore[type-var]
        return graph.link(after, block.key) if after else graph
