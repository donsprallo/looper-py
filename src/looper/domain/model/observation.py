"""Everything the checks are allowed to look at, taken once per run.

Gathered in one place and handed to every check, so that twenty
expectations cost one reading of each recording rather than twenty --
and so that all twenty are looking at the same window rather than at
twenty slightly different ones.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from looper.domain.model.boot import BootChain, PartitionHeader
from looper.domain.model.call_sites import CallSite, PinChange
from looper.domain.model.dma import DmaChannels
from looper.domain.model.event_loss import EventLoss
from looper.domain.model.footprint import Footprint
from looper.domain.model.interrupt_facts import InterruptMark, RunFindingReading
from looper.domain.model.interrupts import Interrupts
from looper.domain.model.marks import FlashMark, ResetMark
from looper.domain.model.profile import Profile
from looper.domain.model.pwm import PinDelay, PinMeasurement, PwmOutputs, PwmWindow
from looper.domain.model.readings import CallTiming, Exchange, MemoryUsage, Sample
from looper.domain.model.switching_marks import SwitchingRecord


@dataclass(frozen=True)
class Observation:
    """Everything the checks are allowed to look at, taken once per run.

    Attributes:
        samples: The analog samples recorded over the window.
        exchanges: What crossed the buses over the window.
        timings: What the adapter boundary was asked, since it was reset.
        elapsed_seconds: Simulated time the window covered.
        lost: Events the recording could not keep, by where. A fast channel
            fills a ring faster than any client empties it, and a check
            that pretended otherwise would quietly measure the ring. The
            server does not say whether they were samples or exchanges.
        memory: The heap and the stack, which say nothing at all in a
            build that is not watching them.
        profile: Where the time went over the window; read only when an
            expectation is about it, since ranking it costs the server a while.
        resets: The resets of the window.
        flash_marks: The flash operations of the window.
        loop_finding: The server's reset loop finding at the window's end, or empty.
        headers: What each partition holds at the window's end (Pro); read
            only when an expectation is about it.
        boot_chains: The run's boot chains at the window's end (Pro); read
            only when an expectation is about them.
        interrupt_marks: The interrupt events of the window.
        interrupts: The sources by name, at the window's end; read with the findings.
        run_findings: The server's findings of the run at the window's end
            (Pro); read only when an expectation is about interrupts.
        dma: The DMA channels by name, at the window's end; read with the
            findings when an expectation is about a channel.
        pwm_outputs: Every PWM output as it stood at the window's start; read
            only when an expectation is about one.
        pwm_windows: What each PWM output an expectation is about did over
            the window, by its name.
        pin_measurements: The server's measurement of each pin an expectation
            is about, by its name.
        pin_names: The pins the firmware registered, to name them when one is missing.
        pin_delays: The server's measurement of each delay between two pins
            an expectation is about.
        footprint: The firmware's size on the target (looper-srv#12); read
            only when an expectation is about it.
        pin_changes: The pin changes of the window; read only when an
            expectation is about the lines that set a pin.
        pin_ids: The pins the firmware registered, by name, read with the pin changes.
        call_sites: The lines of the pin changes' call sites, by call site;
            one the server could not name is missing.
        switching: What the switch networks did over the window; read only
            when an expectation is about them.
    """

    samples: tuple[Sample, ...]
    exchanges: tuple[Exchange, ...]
    timings: tuple[CallTiming, ...]
    elapsed_seconds: float
    lost: EventLoss = field(default_factory=EventLoss)
    memory: MemoryUsage = field(default_factory=MemoryUsage)
    profile: Profile = field(default_factory=Profile)
    resets: tuple[ResetMark, ...] = ()
    flash_marks: tuple[FlashMark, ...] = ()
    loop_finding: str = ""
    headers: dict[str, PartitionHeader] = field(default_factory=dict)
    boot_chains: tuple[BootChain, ...] = ()
    interrupt_marks: tuple[InterruptMark, ...] = ()
    interrupts: Interrupts = field(default_factory=Interrupts)
    run_findings: tuple[RunFindingReading, ...] = ()
    dma: DmaChannels = field(default_factory=DmaChannels)
    pwm_outputs: PwmOutputs = field(default_factory=PwmOutputs)
    pwm_windows: dict[str, PwmWindow] = field(default_factory=dict)
    pin_measurements: dict[str, PinMeasurement] = field(default_factory=dict)
    pin_names: tuple[str, ...] = ()
    pin_delays: dict[PinDelay, PinMeasurement] = field(default_factory=dict)
    footprint: Footprint | None = None
    pin_changes: tuple[PinChange, ...] = ()
    pin_ids: dict[str, int] = field(default_factory=dict)
    call_sites: dict[int, CallSite] = field(default_factory=dict)
    switching: SwitchingRecord | None = None

    @property
    def lost_events(self) -> int:
        """How many events the recording could not keep, wherever they were lost."""
        return self.lost.total

    @property
    def sample_loss_note(self) -> str:
        """What to add to an observation when events were discarded."""
        return self.lost.note()

    @property
    def exchange_loss_note(self) -> str:
        """What to add to an observation when events were discarded."""
        return self.lost.note()

    def samples_of(self, channel_id: int) -> tuple[Sample, ...]:
        """The samples of one channel, oldest first."""
        return tuple(sample for sample in self.samples if sample.channel_id == channel_id)

    def exchanges_on(self, bus_id: int) -> tuple[Exchange, ...]:
        """The exchanges on one bus, oldest first."""
        return tuple(exchange for exchange in self.exchanges if exchange.bus_id == bus_id)

    def timing_of(self, function: str) -> CallTiming | None:
        """The calls of one function, or None when it was never called."""
        for timing in self.timings:
            if timing.function == function:
                return timing
        return None
