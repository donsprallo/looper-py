"""The Bench page: every device of a bench as a card, each join as a rail, every wire (Pro).

One server answers for the whole bench (bench stage 2, L2-5). Every text and
count here is the server's; `revision` moves when a card, a rail or a wire
comes, goes or changes its state, not with the counts.
"""

from __future__ import annotations

from dataclasses import dataclass

from looper.domain.model.bench import JoinKind
from looper.domain.model.bench_wires import BenchPinWire


@dataclass(frozen=True)
class BenchCardPort:
    """A port of a card: a joined bus or the end of a wire.

    Attributes:
        key: The node key on that device's Device page, ``bus:CAN1``, ``pin:HEAT_REQ``.
        label: ``CAN1``, ``HEAT_REQ``.
        is_input: Whether a wire ends here.
        level_text: A pin's level, ``high``; empty for a bus.
        joined: Whether a join or a wire is on it.
    """

    key: str
    label: str = ""
    is_input: bool = False
    level_text: str = ""
    joined: bool = False


@dataclass(frozen=True)
class BenchCard:
    """One device of the bench.

    Attributes:
        device: Its name on the bench.
        mcu: ``STM32G474``; empty when its project names none.
        index: Its index on the bench.
        this_device: Whether it is the device of the server that answered.
        leader: Whether it leads the bench.
        where_text: ``this window``, ``own window``, ``this PC``.
        windows: The windows attached to its server.
        state_text: ``runs``, ``held``, ``reset · life 2``.
        fault: Whether it stopped or does not answer.
        cost_text: Its share of the bench's real time, ``takes 38 %``.
        hover_text: The whole of it, in a sentence.
        ports: Its joined buses, then the ends of its wires.
    """

    device: str
    mcu: str = ""
    index: int = 0
    this_device: bool = False
    leader: bool = False
    where_text: str = ""
    windows: int = 0
    state_text: str = ""
    fault: bool = False
    cost_text: str = ""
    hover_text: str = ""
    ports: tuple[BenchCardPort, ...] = ()


@dataclass(frozen=True)
class BenchTap:
    """A device on a rail.

    Attributes:
        device: The device.
        port_key: Its card's port, ``bus:CAN1``.
        text: What it sent, ``928 frames``, a UART's ``312 B``.
        host: Whether it is a breakout's tap on the host.
        hover_text: The whole of it, in a sentence.
    """

    device: str
    port_key: str = ""
    text: str = ""
    host: bool = False
    hover_text: str = ""


@dataclass(frozen=True)
class BenchRail:
    """A join of the bench.

    Attributes:
        join: Its name in the bench file.
        kind: CAN or UART.
        title: ``CAN1 · 500 kbit/s``, ``CONSOLE · UART2 ⇄ UART1 · 115 200 baud``.
        taps: Each device on it, in the bench file's order.
        traffic_text: ``1 240 frames · last from gateway · 4 ms ago``.
        hover_text: The whole of it, in a sentence.
    """

    join: str
    kind: JoinKind = JoinKind.CAN
    title: str = ""
    taps: tuple[BenchTap, ...] = ()
    traffic_text: str = ""
    hover_text: str = ""


@dataclass(frozen=True)
class BenchBoard:
    """The Bench page as one server answers it.

    Attributes:
        revision: Moves when a card, a rail or a wire changes.
        title: ``BENCH · 3 devices · one clock · thermostat leads``.
        now_text: ``4.214 s``.
        cards: The leader first, then in the bench's order.
        rails: The joins, in the bench file's order.
        wires: Every wire of the bench.
        empty_text: Off a bench, the one sentence; empty on one.
    """

    revision: int
    title: str = ""
    now_text: str = ""
    cards: tuple[BenchCard, ...] = ()
    rails: tuple[BenchRail, ...] = ()
    wires: tuple[BenchPinWire, ...] = ()
    empty_text: str = ""

    @property
    def on_bench(self) -> bool:
        """Whether the device is on a bench: off one, the page has only its sentence."""
        return not self.empty_text

    def card(self, device: str) -> BenchCard:
        """The card of `device`.

        Raises:
            KeyError: If no device of the bench is called so.
        """
        for card in self.cards:
            if card.device == device:
                return card
        raise KeyError(device)

    def rail(self, join: str) -> BenchRail:
        """The rail of the join `join`.

        Raises:
            KeyError: If the bench has no such join.
        """
        for rail in self.rails:
            if rail.join == join:
                return rail
        raise KeyError(join)
