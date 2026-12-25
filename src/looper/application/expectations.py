"""Expecting things of a running firmware, and finding out.

A firmware test has two halves. Setting the scene -- driving an input,
putting a frame on a bus -- which is what `Simulation` is for, and saying
what should then be true, which is this.

Expectations are declared first and checked afterwards, against one window
of time. That ordering is what lets twenty of them cost one reading of
each recording, and it is also what lets a check look at the whole window
rather than at the instant it happened to run.

On a halted clock the window is advanced rather than waited out, so a test
takes as long as the firmware needs and not a second more, and two runs
see the same thing. On a clock that runs by itself the window is waited
out on the host and cut by simulated time.
"""

from __future__ import annotations

import time
from typing import Any

from looper.application.arguments import finite_seconds, microseconds_of
from looper.application.call_site_window import CallSiteWindow
from looper.application.commutation_subjects import CommutationExpectation
from looper.application.ethernet import ethernet_bus
from looper.application.ethernet_subjects import EthernetExpectation
from looper.application.event_window import WindowReader
from looper.application.interrupt_subjects import (
    DmaExpectation,
    InterruptExpectation,
    InterruptsExpectation,
    RunFindingsExpectation,
)
from looper.application.ports import Inspector, SimulationRefusedError
from looper.application.pulses import PulseWindow
from looper.application.pwm_subjects import PinExpectation, PwmExpectation
from looper.application.subjects import (
    BootChainExpectation,
    BusExpectation,
    CallExpectation,
    ChannelExpectation,
    FlashExpectation,
    FootprintExpectation,
    MemoryExpectation,
    ProfileExpectation,
    ResetExpectation,
    StackExpectation,
)
from looper.application.switching_subjects import (
    PathExpectation,
    SwitchingExpectation,
    SwitchingWindow,
)
from looper.domain.checks import Check, FirmwareIsAlive
from looper.domain.model import (
    ClockMode,
    ExpectationReport,
    MemoryUsage,
    Observation,
    Profile,
    RunStatus,
)
from looper.domain.model.event_recording import EventRecording
from looper.domain.model.pwm import PinDelay

MICROSECONDS_PER_SECOND = 1_000_000


class Expectations:
    """Collects what should be true, then finds out whether it is.

    Declare, then evaluate::

        check = simulation.expect()
        check.channel(0, "P1A").reaches(1.0, tolerance=0.01, within_seconds=0.2)
        check.call("adapter_spi_dma_transfer").happened_at(8000)
        check.bus(2, "CAN2").nothing_refused()

        assert check.evaluate(for_seconds=1.0)
    """

    def __init__(self, inspector: Inspector) -> None:
        self._inspector = inspector
        self._checks: list[Check] = []
        self._reads_profile = False
        self._reads_headers = False
        self._reads_run_findings = False
        self._reads_dma = False
        self._reads_chains = False
        self._reads_footprint = False
        self._recorded_sources: list[str] = []
        self._pulses = PulseWindow(inspector)
        self._call_sites = CallSiteWindow(inspector)
        self._switching = SwitchingWindow(inspector)

    def add(self, check: Check) -> Expectations:
        """Take one more expectation, and allow another to be chained."""
        self._checks.append(check)
        return self

    def channel(self, channel_id: int, name: str = "") -> ChannelExpectation:
        """Expect something of one analog channel."""
        return ChannelExpectation(self, channel_id, name or f"channel {channel_id}")

    def bus(self, bus_id: int, name: str = "") -> BusExpectation:
        """Expect something of one bus."""
        return BusExpectation(self, bus_id, name or f"bus {bus_id}")

    def ethernet(self, name: str = "") -> EthernetExpectation:
        """Expect something of an Ethernet bus: the only one, or the one named.

        Raises:
            SimulationRefusedError: If there is no such Ethernet bus, or
                there are several and none was named.
        """
        return EthernetExpectation(self, ethernet_bus(self._inspector, name))

    def call(self, function: str) -> CallExpectation:
        """Expect something of one adapter function."""
        return CallExpectation(self, function)

    def memory(self) -> MemoryExpectation:
        """Expect something of the heap."""
        return MemoryExpectation(self)

    def stack(self) -> StackExpectation:
        """Expect something of the stack."""
        return StackExpectation(self)

    def profile(self) -> ProfileExpectation:
        """Expect something of where the firmware spends its time.

        Only a window with such an expectation reads the profile, because
        ranking it takes the server a while.
        """
        self._reads_profile = True
        return ProfileExpectation(self)

    def reset(self, cause: str = "") -> ResetExpectation:
        """Expect something of the firmware's resets: ``watchdog``, ``software``, ... or any."""
        return ResetExpectation(self, cause)

    def flash(self) -> FlashExpectation:
        """Expect something of the flash."""
        return FlashExpectation(self)

    def boot_chain(self) -> BootChainExpectation:
        """Expect something of the way the board started: its boot chain (Pro)."""
        return BootChainExpectation(self)

    def reads_boot_chains(self) -> None:
        """Have the window read the boot chains at its end, which only some checks need."""
        self._reads_chains = True

    def footprint(self) -> FootprintExpectation:
        """Expect something of the firmware's size on the target, from the cross ELF."""
        self._reads_footprint = True
        return FootprintExpectation(self)

    def reads_headers(self) -> None:
        """Have the window read the partitions' headers at its end, which only some checks need."""
        self._reads_headers = True

    def reads_run_findings(self) -> None:
        """Have the window read the run's findings and sources at its end (Pro)."""
        self._reads_run_findings = True

    def records(self, source: str) -> None:
        """Have the window record a source's ISRs, which the server records only when asked."""
        if source not in self._recorded_sources:
            self._recorded_sources.append(source)

    def reads_dma(self) -> None:
        """Have the window read the DMA channels at its end, with the findings."""
        self._reads_dma = True

    def dma(self, channel: str) -> DmaExpectation:
        """Expect something of one DMA channel, by its name (Pro)."""
        return DmaExpectation(self, channel)

    def interrupt(self, source: str) -> InterruptExpectation:
        """Expect something of one interrupt source, by its name (Pro)."""
        return InterruptExpectation(self, source)

    def interrupts(self) -> InterruptsExpectation:
        """Expect something of the interrupts as a whole: how long they were masked (Pro)."""
        return InterruptsExpectation(self)

    def run_findings(self) -> RunFindingsExpectation:
        """Expect something of the server's findings of the run (Pro)."""
        return RunFindingsExpectation(self)

    def pwm(self, name: str) -> PwmExpectation:
        """Expect something of one PWM output, by its name in contract.toml."""
        return PwmExpectation(self, name)

    def commutation(self, *phases: str) -> CommutationExpectation:
        """Expect something of PWM legs together, a motor's phases by their contract names."""
        return CommutationExpectation(self, phases)

    def pin(self, name: str) -> PinExpectation:
        """Expect something of one pin, by the name the firmware registered.

        Its pulses are measured, and the lines that set it named, only when
        an expectation is about them.
        """
        return PinExpectation(self, name)

    def reads_pwm(self, name: str) -> None:
        """Have the window read an output at its start and measure it at its end."""
        self._pulses.wants_pwm(name)

    def reads_pwm_leg(self, name: str) -> None:
        """Have the window read an output as a leg, which needs a server with PWM legs."""
        self._pulses.wants_leg(name)

    def measures_pin(self, name: str) -> None:
        """Have the window measure a pin's pulses at its end."""
        self._pulses.wants_pin(name)

    def names_lines_of(self, name: str) -> None:
        """Have the window name the lines that set a pin, once it has passed."""
        self._call_sites.wants_pin(name)

    def measures_delay(self, delay: PinDelay) -> None:
        """Have the window measure the delay from one pin's edges to another's at its end."""
        self._pulses.wants_delay(delay)

    def path(self, one: str, other: str) -> PathExpectation:
        """Expect something of the path between two nets of the switch networks."""
        return PathExpectation(self, one, other)

    def switching(self, network: str = "*") -> SwitchingExpectation:
        """Expect something of a switch network's rules and budget; ``*`` for every one."""
        return SwitchingExpectation(self, network)

    def break_before_make(
        self, nets: str, min_gap_seconds: float, network: str = "*"
    ) -> Expectations:
        """Expect each net matching `nets` (``OUT*``) alone at least the gap between partners."""
        return self.switching(network).break_before_make(nets, min_gap_seconds)

    def reads_switching(self) -> None:
        """Have the window read the switch networks at its start and their events."""
        self._switching.want()

    def firmware_is_alive(self) -> Expectations:
        """Expect the firmware to still be reaching the adapter at all."""
        return self.add(FirmwareIsAlive())

    def evaluate(self, for_seconds: float = 1.0) -> ExpectationReport:
        """Watch for a while, then check everything that was declared.

        The recordings and measurements are cleared first, so a check sees
        the window and not whatever happened before it. They are cleared for
        every client of the simulation: there is one simulation, and the
        clear begins a new recording epoch for all of them.

        The clock mode is read at the start of every window, because any
        client may have switched it. A halted clock is run for the window; a
        clock that runs by itself is waited out.

        Raises:
            SimulationRefusedError: If a debugger halts the firmware, another
                client cleared the recording meanwhile, the clock refuses, or
                the server has no PWM outputs or does not measure pins and an
                expectation is about them.
        """
        start = self._begin_window()
        self._let_time_pass(start.clock_mode, for_seconds)
        end = self._inspector.run_state()
        observed = self._observe(start, end)
        return ExpectationReport(outcomes=tuple(check.evaluate(observed) for check in self._checks))

    def _begin_window(self) -> RunStatus:
        """Clear what was recorded and say where the window starts."""
        before = self._inspector.run_state()
        if before.hold_reason:
            raise SimulationRefusedError(before.hold_reason)
        self._pulses.begin(before.now_us)
        self._call_sites.begin()
        if self._recorded_sources:
            # At least in summary, so that nothing another client records is taken away.
            wanted = dict.fromkeys(self._recorded_sources, "summary")
            self._inspector.set_event_recording(EventRecording(interrupts=wanted, at_least=True))
        self._inspector.clear_recordings(before.epoch)
        self._inspector.clear_measurements()
        started = self._inspector.run_state()
        self._switching.begin(started.now_us)
        return started

    def _let_time_pass(self, clock_mode: ClockMode, seconds: float) -> None:
        """Run a halted clock for the span, or wait for one that runs by itself."""
        if clock_mode is ClockMode.HELD:
            self._inspector.run_for(microseconds_of("seconds", seconds))
        else:
            time.sleep(finite_seconds("seconds", seconds))

    def _observe(self, start: RunStatus, end: RunStatus) -> Observation:
        """Count the calls straight after the clock, then read the window's events.

        The firmware may keep running while it is read. A rate is calls over
        time, so the clock is read first and the calls straight after it:
        the server counts the calls at the start of its answer and then
        ranks the profile beside them, which takes a while, and that while
        must not land in the window.
        """
        timings = self._inspector.read_timings()
        events = WindowReader(self._inspector, start, end.now_us).read()
        return Observation(
            samples=events.samples,
            exchanges=events.exchanges,
            timings=timings,
            elapsed_seconds=(end.now_us - start.now_us) / MICROSECONDS_PER_SECOND,
            lost=events.lost,
            memory=self._memory(),
            profile=self._profile(),
            resets=events.resets,
            flash_marks=events.flash_marks,
            loop_finding=self._inspector.read_lives().loop_finding,
            headers=self._inspector.read_headers() if self._reads_headers else {},
            boot_chains=self._inspector.read_boot_chains() if self._reads_chains else (),
            interrupt_marks=events.interrupt_marks,
            footprint=self._inspector.read_footprint() if self._reads_footprint else None,
            **self._pulses.observed(start.now_us, end.now_us, events.pwm_changes),
            **self._call_sites.observed(events.pin_changes),
            **self._switching.observed(events.switching_marks),
            **self._judged(),
        )

    def _judged(self) -> dict[str, Any]:
        """The run's findings and the sources by name, when an expectation is about them (Pro)."""
        if not self._reads_run_findings:
            return {}
        judged: dict[str, Any] = {
            "run_findings": self._inspector.read_run_findings(),
            "interrupts": self._inspector.read_interrupts(),
        }
        if self._reads_dma:
            judged["dma"] = self._inspector.read_dma()
        return judged

    def _profile(self) -> Profile:
        """The window's profile, when an expectation is about it; nothing measured otherwise."""
        if not self._reads_profile:
            return Profile()
        return self._inspector.read_profile()

    def _memory(self) -> MemoryUsage:
        """The heap and the stack, or nothing known when the build cannot be read."""
        try:
            return self._inspector.read_memory()
        except SimulationRefusedError:
            return MemoryUsage()
