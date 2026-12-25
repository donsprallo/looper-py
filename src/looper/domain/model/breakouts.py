"""Breakouts: a UART port, a CAN bus or an Ethernet bus of the simulation opened on the host.

A program on the computer the server runs on -- a terminal, pyserial over
``socket://``, python-can's socketcand interface -- then talks to the
firmware as it talks to a board. What may be opened, where it is reached and
every sentence about it are the server's (looper-srv#38); this only keeps
them in the shape a test reads. Times are simulated microseconds.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class BreakoutKind(StrEnum):
    """How a bus is opened on the host: the ``as`` of ``[[breakouts]]`` in looper.toml."""

    #: One end of a COM pair (com0com) on Windows; the other end is the host program's.
    COM = "com"
    #: Raw bytes on 127.0.0.1, for a UART: PuTTY "Raw", pyserial ``socket://``.
    TCP = "tcp"
    #: A pty with a stable link, for a UART; Linux and macOS.
    PTY = "pty"
    #: A socketcand server in rawmode on 127.0.0.1, for CAN: python-can, SavvyCAN.
    SOCKETCAND = "socketcand"
    #: Linux: an existing SocketCAN interface, ``port="vcan0"``; a real adapter (``can0``) is Pro.
    #: candump, Wireshark, python-can ``socketcan`` see the simulation directly.
    SOCKETCAN = "socketcan"
    #: A UDP port on 127.0.0.1, for Ethernet: one MAC frame a datagram, from its
    #: destination address on.
    UDP = "udp"
    #: A transport the board code made; listed, never opened or closed by a client.
    TRANSPORT = "transport"


class BreakoutOverflow(StrEnum):
    """What happens when the host sends faster than the firmware reads."""

    #: The rest waits on the host side; nothing is lost. The only rule TCP and socketcand take.
    HOLD = "hold"
    #: What does not fit is thrown away and counted, as on a UART without flow control.
    DROP = "drop"


class BreakoutProtocol(StrEnum):
    """What a breakout speaks on the host side."""

    #: A UART's bytes as they are; socketcand speaks its own.
    RAW = "raw"
    #: CAN as Lawicel ASCII over a COM port, a pty or TCP: CANHacker, SavvyCAN,
    #: python-can ``slcan``, Linux's ``slcand``.
    SLCAN = "slcan"


class BreakoutOrigin(StrEnum):
    """Who made a breakout."""

    #: A client: a window's dialog, or a test through `open_breakout`.
    CLIENT = "client"
    #: ``[[breakouts]]`` of looper.toml, opened at 0 s of every start.
    LOOPER_TOML = "looper_toml"
    #: The firmware's board code; a client cannot close it.
    BOARD_CODE = "board_code"


@dataclass(frozen=True)
class BreakoutKindOption:
    """One kind a bus could be broken out as, available here or not.

    Attributes:
        kind: The kind.
        name_text: ``COM port``, ``TCP``, ``pty``, ``socketcand``.
        description_text: ``raw bytes on 127.0.0.1 – PuTTY "Raw", socket://``.
        available: Whether this server can open it for this bus.
        reason_text: Why not, when it is not: ``pty needs Linux or macOS; …``.
        guide_url: The guide that helps, where one does; else empty.
        licence_text: The sentence for a kind only Pro opens here; else empty.
        overflows: The overflow rules it takes, hold first.
        preselected: The kind the dialog opens on.
        number_text: TCP, socketcand and UDP: what number 0 asks for, ``29536``.
    """

    kind: BreakoutKind
    name_text: str = ""
    description_text: str = ""
    available: bool = False
    reason_text: str = ""
    guide_url: str = ""
    licence_text: str = ""
    overflows: tuple[BreakoutOverflow, ...] = ()
    preselected: bool = False
    number_text: str = ""


@dataclass(frozen=True)
class HostPort:
    """A COM port of this computer, or a pty looper made.

    Attributes:
        kind: COM or PTY.
        name: ``COM5``, ``/dev/pts/4``.
        partner: The other end of its pair, ``COM6``; empty for a real port.
        state_text: ``pair of COM6 · free``, ``USB serial, not a pair``.
        free: Free to open, its partner too where it has one.
        real: A real port, no end of a pair: a breakout to it is Pro.
        preselected: The one the dialog preselects.
    """

    kind: BreakoutKind
    name: str
    partner: str = ""
    state_text: str = ""
    free: bool = False
    real: bool = False
    preselected: bool = False


@dataclass(frozen=True)
class BreakoutKinds:
    """What a bus can be broken out as on this computer, in the server's words.

    Attributes:
        title: ``Break out UART1 to the host``.
        bus_id: The bus.
        bus_label: ``UART1``.
        uart_port: The UART's port; 0 for CAN.
        kinds: Every kind the bus could take, available or not.
        ports: The COM ports of this computer, or the ptys looper made.
        overflow_text: What hold and drop mean.
        footer_text: How long a breakout lasts.
        existing_breakout_id: The bus's breakout already open; 0 when none is.
        existing_text: Why a second one is not offered; empty when none is open.
    """

    title: str
    bus_id: int
    bus_label: str
    uart_port: int = 0
    kinds: tuple[BreakoutKindOption, ...] = ()
    ports: tuple[HostPort, ...] = ()
    overflow_text: str = ""
    footer_text: str = ""
    existing_breakout_id: int = 0
    existing_text: str = ""

    def kind(self, kind: BreakoutKind | str) -> BreakoutKindOption:
        """The option of one kind, ``kinds.kind("tcp").available``.

        Raises:
            KeyError: If the server does not list that kind for this bus.
        """
        for option in self.kinds:
            if option.kind == kind:
                return option
        listed = ", ".join(option.kind for option in self.kinds) or "none"
        raise KeyError(f"{self.bus_label} lists no breakout kind {kind!r}; it lists {listed}")


@dataclass(frozen=True)
class Breakout:
    """One breakout, open, waiting or failed, as the host node shows it.

    Attributes:
        breakout_id: Its number; 0 for an entry of looper.toml that never opened.
        bus_id: The bus.
        bus_label: ``UART1``.
        uart_port: The UART's port; 0 for CAN.
        bus_kind: ``uart``, ``can`` or ``ethernet``.
        kind: How it is opened.
        overflow: Its overflow rule.
        origin: Who made it.
        origin_text: ``opened while running``, ``from looper.toml``.
        where_text: Where the host reaches it: ``127.0.0.1:27000``,
            ``socketcand :29536``, ``COM6``, the pty's link.
        state_text: ``waiting for a client``, ``open``, ``2 clients``,
            ``waits for the run``, ``cannot open COM5``.
        program_text: The program at the other end, where the server can tell.
        clients: How many TCP or socketcand clients are connected.
        count_in: Bytes (UART) or frames (CAN, Ethernet) the host sent in.
        count_out: Bytes or frames the firmware sent out.
        unit: ``B`` or ``frames``.
        waiting_on_host: What waits on the host side under hold.
        dropped_in: What drop threw away coming in.
        not_taken_out: What the host did not take going out.
        traffic_text: ``in 12 B · out 1.4 kB`` and the notes that are not zero.
        notes_text: The notes alone, ``64 B wait on the host``.
        instruction_text: The one sentence to act on, ``Connect a raw TCP
            client to 127.0.0.1:27000 – …``.
        hover_text: The breakout in one line, with the instruction.
        toml_text: The ``[[breakouts]]`` entry that makes it again.
        via_text: On a bench, the device whose server holds it; empty in stage 1.
        failed: It cannot open, or is gone.
        closable: Whether `close_breakout` takes it.
        close_text: Why not, when it does not.
        port: The COM port it was asked for.
        number: The TCP number it listens on (TCP, socketcand), or the UDP
            port; a client reaches it on ``127.0.0.1`` at this number.
        link: The pty's link.
        opened_at_us: When it opened; 0 while it never did.
        protocol: What it speaks on the host side: ``slcan`` for CAN over
            ``com``, ``pty`` or ``tcp``.
        listen_only: SLCAN: the tool opened the channel listen-only; it sends
            nothing and acknowledges nothing.
        hosting_device: On a bench, the device whose server holds it: on a
            joined CAN bus the host program is a node of the shared wire,
            and every device of the bench sees its frames; empty off a bench.
        notice_text: What the server said when the call that returned this
            view opened or changed it, ``UART1 is on the host as
            127.0.0.1:27000. …``; empty in a listing.
        listen_address: UDP: the address it listens on, ``127.0.0.1``.
        peer: UDP: where the firmware's frames go, ``127.0.0.1:47000``; empty
            when they go to whoever wrote last.
        refused_in: UDP: datagrams that were refused, no frame by their length
            or from another computer than the peer; none of them is an exchange.
    """

    breakout_id: int
    bus_id: int
    bus_label: str
    kind: BreakoutKind
    uart_port: int = 0
    bus_kind: str = ""
    overflow: BreakoutOverflow = BreakoutOverflow.HOLD
    origin: BreakoutOrigin = BreakoutOrigin.CLIENT
    origin_text: str = ""
    where_text: str = ""
    state_text: str = ""
    program_text: str = ""
    clients: int = 0
    count_in: int = 0
    count_out: int = 0
    unit: str = ""
    waiting_on_host: int = 0
    dropped_in: int = 0
    not_taken_out: int = 0
    traffic_text: str = ""
    notes_text: str = ""
    instruction_text: str = ""
    hover_text: str = ""
    toml_text: str = ""
    via_text: str = ""
    failed: bool = False
    closable: bool = False
    close_text: str = ""
    port: str = ""
    number: int = 0
    link: str = ""
    opened_at_us: int = 0
    notice_text: str = ""
    protocol: BreakoutProtocol = BreakoutProtocol.RAW
    listen_only: bool = False
    hosting_device: str = ""
    listen_address: str = ""
    peer: str = ""
    refused_in: int = 0


@dataclass(frozen=True)
class Breakouts:
    """Every breakout of the simulation, in the order they were made.

    Attributes:
        revision: One more whenever a breakout comes, goes or changes its state.
        breakouts: The breakouts.
    """

    revision: int = 0
    breakouts: tuple[Breakout, ...] = ()

    def on(self, bus_label: str, uart_port: int = 0) -> Breakout:
        """The breakout of one bus, ``breakouts.on("CAN1")``; a UART's by its port.

        Raises:
            KeyError: If that bus has no breakout.
        """
        for breakout in self.breakouts:
            if breakout.bus_label == bus_label and breakout.uart_port == uart_port:
                return breakout
        where = f"{bus_label} port {uart_port}" if uart_port else bus_label
        raise KeyError(f"{where} has no breakout")


@dataclass(frozen=True)
class BreakoutRequest:
    """A breakout to open, or the new settings of one to change.

    Attributes:
        bus_id: The bus.
        kind: How to open it.
        uart_port: The UART's port; 0 for CAN.
        port: COM: looper's end of the pair, ``COM5``.
        number: TCP, socketcand: the TCP number; 0 for any free one
            (socketcand: 29536). UDP: the port; 0 for any free one.
        link: pty: the link; empty for the default.
        overflow: The overflow rule.
        breakout_id: The breakout to change; 0 to open one.
        protocol: What it speaks on the host side; raw lets the server take
            the one the bus and the kind need (SLCAN for CAN over a byte port).
        peer: UDP: where the firmware's frames go; empty for whoever wrote
            last; None leaves it as it is.
    """

    bus_id: int
    kind: BreakoutKind
    uart_port: int = 0
    port: str = ""
    number: int = 0
    link: str = ""
    overflow: BreakoutOverflow = BreakoutOverflow.HOLD
    breakout_id: int = 0
    protocol: BreakoutProtocol = BreakoutProtocol.RAW
    peer: str | None = None


@dataclass(frozen=True)
class RunBreakouts:
    """What the run's header says about the breakouts, in the server's words.

    Attributes:
        open_breakouts: How many are open now, from any origin.
        clock_text: The end of the clock's text where run and host
            disagree, ``host falls behind``; empty otherwise.
        clock_hover_text: The clock's hover line, halted: ``1 breakout is
            open; what the host sends waits for the next run.``
        traffic_text: ``⇱ 2``; empty while none is open.
        traffic_hover_text: ``2 breakouts open: UART1 as COM6, …``.
    """

    open_breakouts: int = 0
    clock_text: str = ""
    clock_hover_text: str = ""
    traffic_text: str = ""
    traffic_hover_text: str = ""
