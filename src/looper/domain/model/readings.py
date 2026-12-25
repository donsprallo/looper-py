"""What a simulation answers with, as this library holds it.

Plain values, one per thing the inspector contract describes and a check
looks at. They carry what the contract carries and nothing it does not:
where the contract offers a derived value -- whether an exchange was
refused, how many calls went unanswered -- it is a property here, worked
out from the fields alone.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from looper.domain.model.breakouts import RunBreakouts
from looper.domain.model.bus_decoders import BusSignal
from looper.domain.model.call_sites import PinChange
from looper.domain.model.ethernet import EthernetHead
from looper.domain.model.event_loss import EventLoss
from looper.domain.model.graph_switches import GraphSwitchMark
from looper.domain.model.halt import Halt
from looper.domain.model.heap import HeapUsage
from looper.domain.model.interrupt_facts import InterruptMark
from looper.domain.model.marks import FlashMark, ResetMark
from looper.domain.model.pwm import PwmChange
from looper.domain.model.rtt import RttBytes
from looper.domain.model.switching_marks import SwitchingMark
from looper.domain.model.time_models import ActiveTimeModel, TimeModel


class ClockMode(StrEnum):
    """How a simulation's clock goes.

    Any client may switch it while the simulation runs, so it is read when
    it matters and not once at the start.
    """

    #: The clock is halted: it runs only when a client lets time pass.
    HELD = "held"
    PACED = "paced"
    MAX = "max"


@dataclass(frozen=True)
class Description:
    """What a server says about the simulation it serves.

    Attributes:
        contract_version: The version of the inspector contract it speaks.
        firmware_name: What the firmware calls itself.
        definition_path: The build definition it was started with, empty
            when it was started without one.
        reads_the_build: Whether the debug information could be read.
        edition: ``pro`` when the server's licence unlocks a Pro part, else ``free``.
        licence_note: Why it is free, or that the licence ran out; empty otherwise.
        pro_parts: The parts of looper Pro the licence unlocks now, by the
            names a licence file uses (``architecture``, ``bootloader``,
            ``run-findings``, ``scenarios``), so that a test can skip what
            it cannot use before asking.
        time_models: The time models the simulation can restart with, in
            the server's order; empty from a server that predates them.
        capabilities: What the server offers beyond the core of the contract,
            by the contract's names without their prefix, lower case: ``pwm``,
            ``pin_measure``, ``interrupts``.
    """

    contract_version: int
    firmware_name: str
    definition_path: str = ""
    reads_the_build: bool = False
    edition: str = "free"
    licence_note: str = ""
    pro_parts: tuple[str, ...] = ()
    time_models: tuple[TimeModel, ...] = ()
    capabilities: tuple[str, ...] = ()


@dataclass(frozen=True)
class Sample:
    """One recorded value of an analog channel, at a simulated time in microseconds."""

    channel_id: int
    sim_us: int
    value: float
    event_seq: int


@dataclass(frozen=True)
class Exchange:
    """One recorded exchange on a bus.

    Attributes:
        bus_id: The bus it crossed.
        sim_us: When it ended, in simulated microseconds.
        address: Where on the bus it was addressed, as the number a caller
            matches on.
        display_address: The same address as this library shows it, in hexadecimal.
        direction: ``outbound`` when the firmware started it, ``inbound``
            otherwise.
        payload: The bytes it carried.
        response: The bytes that answered it, empty when nothing did.
        length: How many bytes the server counted in it.
        accepted: Whether something on the bus took it.
        event_seq: Its place in the event stream.
        sender_device: On a bus joined on a bench: the name of the device
            that sent the frame, ``gateway``, for a frame another device
            sent; empty for this device's own frames and on every other bus.
        sender_text: What the server shows as its sender, ``gateway``.
        acknowledged_by_text: Who took part in the acknowledge,
            ``acknowledged by thermostat``; empty when nobody did.
        refused_text: Why nobody acknowledged it, naming the other device's
            state; empty when somebody did.
        from_host: Whether a program on the host sent it through a
            breakout; its `sender_text` is then ``host``.
        host_text: For one from the host, the Exchange tab's sentence:
            ``From the host through 127.0.0.1:27000 · entered at 1.1000 s.``
        call_site: The firmware's line that sent it, as a link-time address;
            0 when nobody knows, and for every frame the firmware did not send.
        late_us: On a loose bench, how much later than its end it reached
            this device; 0 on time.
        late_text: ``arrived 412 µs late: the bench runs loose (1 ms).``;
            empty on time.
        ethernet: The head of the frame on an Ethernet bus, where `address`
            is the EtherType and `payload` the whole frame; None elsewhere.
    """

    bus_id: int
    sim_us: int
    address: int
    display_address: str
    direction: str
    payload: bytes
    response: bytes
    length: int
    accepted: bool
    event_seq: int
    sender_device: str = ""
    sender_text: str = ""
    acknowledged_by_text: str = ""
    refused_text: str = ""
    from_host: bool = False
    host_text: str = ""
    call_site: int = 0
    late_us: int = 0
    late_text: str = ""
    ethernet: EthernetHead | None = None

    @property
    def was_refused(self) -> bool:
        """Whether nothing on the bus took it."""
        return not self.accepted

    @property
    def from_peer(self) -> bool:
        """Whether another device of the bench sent it."""
        return bool(self.sender_device)


@dataclass(frozen=True)
class EventPage:
    """One page of the event stream: samples, exchanges, resets and flash operations.

    Attributes:
        samples: The analog samples on the page.
        exchanges: The bus exchanges on the page.
        next_event_seq: Where the next page begins. Progress is judged by
            this and never by whether the page was empty: a filtered page
            can be empty while more events follow.
        sim_now_us: The simulated time when the server cut the page.
        lost: The events this reader will not get, by where they were lost.
            **Check it in every reading loop**: when it is not empty
            (`lost.total > 0`) the stream has holes -- the simulation's ring
            was overwritten, this client was too slow, or the server no
            longer keeps them -- and a test that counts events or looks for
            one is working on part of the truth. A fast clock can lose
            millions of events in a long run and nothing else says so; the
            first page that reports a loss also raises a one-time
            `RuntimeWarning`.
        epoch_changed: Whether another client cleared the recording since
            the reader's last page.
        resets: The resets on the page.
        flash_marks: The flash operations on the page.
        interrupt_marks: The interrupt events on the page.
        pwm_changes: The changes of the PWM outputs on the page.
        graph_switches: The groups and blocks of the graph switched on the page.
        pin_changes: The pins that changed level on the page.
        rtt: The bytes that moved on a board's RTT channels on the page.
        switching_marks: What the switch networks did on the page.
    """

    samples: tuple[Sample, ...] = ()
    exchanges: tuple[Exchange, ...] = ()
    next_event_seq: int = 0
    sim_now_us: int = 0
    lost: EventLoss = field(default_factory=EventLoss)
    epoch_changed: bool = False
    resets: tuple[ResetMark, ...] = ()
    flash_marks: tuple[FlashMark, ...] = ()
    interrupt_marks: tuple[InterruptMark, ...] = ()
    pwm_changes: tuple[PwmChange, ...] = ()
    graph_switches: tuple[GraphSwitchMark, ...] = ()
    pin_changes: tuple[PinChange, ...] = ()
    rtt: tuple[RttBytes, ...] = ()
    switching_marks: tuple[SwitchingMark, ...] = ()


@dataclass(frozen=True)
class RunStatus:
    """Where the clock is and how it goes.

    Attributes:
        now_us: Simulated microseconds since the start.
        clock_mode: How the clock goes now.
        epoch: The recording epoch; a clear starts the next one.
        next_event_seq: Where the event stream stands.
        target_us: Where a run under way ends, zero when none is.
        hold_reason: Why the firmware answers nothing right now, such as a
            debugger stopped at a line; empty while it runs.
        power_cut_text: The power cut armed, in the server's words; empty
            when none is (Pro).
        pace_ratio: How fast a PACED clock is asked to go, as a multiple of
            real time; 1.0 is real time. Zero while the clock is halted or at
            full speed.
        behind_us: PACED only: simulated time owed to the pace right now.
        slipped_us: PACED only: simulated time given up by re-anchoring
            after a stall, since the pace was last set. A paced clock *may*
            slip, and this is the only way a test learns that it did - a
            measurement over simulated time is worth what this number says
            it is.
        time_model: The time model the simulation runs on; None from a
            server that predates time models.
        bench_text: On a bench, the end of the clock's text: ``bench``,
            ``waiting for gateway``, ``gateway stopped``; empty otherwise.
        peer_stop_text: Why the bench cannot go on because of another
            device, ``gateway stopped at 4.214 s: … The bench is halted.``;
            empty while every device runs.
        bench_chip_text: The header's chip, ``⇄ gateway``; empty off a bench.
        bench_chip_hover_text: The chip's hover.
        breakouts: What the header says about the buses broken out to the host.
        halt: Why it stands, as one value; None while it runs, and from a
            server before the debugger's halt (looper-srv#13).
        life_text: Which boot runs and what reset the one before, in the
            server's words, ``RST 1 · watchdog``; empty before the first reset.
    """

    now_us: int
    clock_mode: ClockMode
    epoch: int
    next_event_seq: int
    target_us: int = 0
    hold_reason: str = ""
    power_cut_text: str = ""
    pace_ratio: float = 0.0
    behind_us: int = 0
    slipped_us: int = 0
    time_model: ActiveTimeModel | None = None
    bench_text: str = ""
    peer_stop_text: str = ""
    bench_chip_text: str = ""
    bench_chip_hover_text: str = ""
    breakouts: RunBreakouts = RunBreakouts()
    halt: Halt | None = None
    life_text: str = ""


@dataclass(frozen=True)
class CallTiming:
    """How often one adapter function was called, and how often answered."""

    function: str
    calls: int
    answered_calls: int

    @property
    def unanswered_calls(self) -> int:
        """Calls that were handed the zero value."""
        return self.calls - self.answered_calls


@dataclass(frozen=True)
class MemoryUsage:
    """The heap and the deepest the stack went.

    Attributes:
        heap: What passed through the allocator.
        stack_bytes: Host stack in use at the deepest moment.
        stack_depth: Frames on the stack then; zero when nothing measured it.
    """

    heap: HeapUsage = HeapUsage()
    stack_bytes: int = 0
    stack_depth: int = 0


@dataclass(frozen=True)
class Pin:
    """One pin the firmware registered.

    Attributes:
        pin_id: The number the simulation knows it by.
        name: What the firmware calls it.
        level: ``high`` or ``low``.
        is_drivable: Whether it is an input a test may drive.
        is_driven_by_graph: Whether a pin target of the signal graph drives
            it; the graph then comes first, and a drive does nothing.
        set_by_text: Who sets it, in the server's words: ``signal graph``
            while the graph drives it; empty otherwise.
        open_drain: Whether it is a wired-AND line: the firmware drives it
            open-drain, or an open-drain pin target is on it. A drive low
            pulls it, a drive high lets go (signals stage 3, S3-5).
        pull_text: Its pull in the server's words: ``pull-up``,
            ``no pull · floating``.
        drivers_text: Who pulls the line low now, or where it went when
            they let go: ``the firmware and the graph pull it low``,
            ``released · pulled up``.
        floating: Nobody pulls the line low and nothing pulls it: it keeps
            its last level.
        drive_text: Why a test cannot drive it, in the server's words:
            ``the firmware drives this output``; on a bench an input a wire
            drives ``gateway's IGN follows thermostat's HEAT_REQ on the
            bench``. Empty when it can be driven.
    """

    pin_id: int
    name: str
    level: str
    is_drivable: bool
    is_driven_by_graph: bool = False
    set_by_text: str = ""
    open_drain: bool = False
    pull_text: str = ""
    drivers_text: str = ""
    floating: bool = False
    drive_text: str = ""


@dataclass(frozen=True)
class Channel:
    """One analog channel the firmware registered, or a signal decoded from a bus.

    Attributes:
        channel_id: The number the simulation knows it by.
        name: What the firmware calls it.
        unit: The unit its values are in, empty when it has none.
        direction: ``input`` for what the firmware reads, ``output`` for
            what it publishes.
        value: The value now.
        is_drivable: Whether a signal may be applied to it.
        display_value: Value and unit as one string, or ``no data``.
        is_silent: Whether it has had no value yet; `value` then says nothing.
        bus_signal: The signal of a DBC it is decoded from, by the server;
            None for a channel of the firmware. Nothing sets such a one.
    """

    channel_id: int
    name: str
    unit: str
    direction: str
    value: float
    is_drivable: bool
    display_value: str = ""
    is_silent: bool = False
    bus_signal: BusSignal | None = None


@dataclass(frozen=True)
class Bus:
    """One bus the simulation models.

    Attributes:
        bus_id: The number the simulation knows it by.
        kind: ``spi``, ``i2c``, ``can``, ``uart`` or ``ethernet``.
        name: What the firmware calls it.
        bitrate_bps: Its bit rate, zero when none was configured.
        accepts_messages: Whether a test may put a message on it. On SPI
            and I2C the firmware is the master and nothing else sends.
        max_payload_bytes: The most bytes one message on it may carry, as
            the simulation says; zero when it does not say.
        accepts_ethernet_frames: Whether a test may put a whole frame on it,
            with ``simulation.ethernet.inject``.
        address_names: What some addresses on it are called, each with its
            number: on an Ethernet bus ``(0x99FE, "TECMP")``.
        link_up: Whether an Ethernet bus's link is up now; None on every other
            kind, and with a looper-rt that does not say it.
        link_text: ``The link of ETH0 is down.``; empty while it is up.
        messages_unavailable_text: Why a test can put no message on it, in the
            server's words; empty where it can.
        jobs_unavailable_text: Why it takes no send job; empty where it does.
    """

    bus_id: int
    kind: str
    name: str
    bitrate_bps: int = 0
    accepts_messages: bool = False
    max_payload_bytes: int = 0
    accepts_ethernet_frames: bool = False
    address_names: tuple[tuple[int, str], ...] = ()
    link_up: bool | None = None
    link_text: str = ""
    messages_unavailable_text: str = ""
    jobs_unavailable_text: str = ""
