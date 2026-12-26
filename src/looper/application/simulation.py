"""What a test does with a running simulation.

Set the scene, let time pass, and say what should then be true. The
simulation behind it may have been started for the test or may be shared
with a window; either way, what is changed here is changed for everybody
looking, because there is one simulation.
"""

from __future__ import annotations

import os
from collections.abc import Callable, Iterable, Iterator, Mapping
from types import TracebackType

from looper.application import pulses
from looper.application.architect import Architect
from looper.application.arguments import microseconds_of, whole_number
from looper.application.bench_membership import BenchMembership
from looper.application.bench_page import BenchPage
from looper.application.bench_wiring import BenchWiring
from looper.application.board_debugging import BoardDebugging
from looper.application.board_reading import BoardReading
from looper.application.bootloader import Otp
from looper.application.breakout_access import BreakoutAccess
from looper.application.bus_decoding import BusDecoding
from looper.application.call_site_window import call_sites_by_address
from looper.application.chain_runs import run_until_chain
from looper.application.code_reading import complete
from looper.application.display_reading import DisplayReading
from looper.application.ethernet import Ethernet
from looper.application.event_stream import EventStream
from looper.application.expectations import MICROSECONDS_PER_SECOND, Expectations
from looper.application.graph_switching import GraphSwitching
from looper.application.inputs import Inputs
from looper.application.journal_reading import JournalReading
from looper.application.memories import Flash, Retained
from looper.application.ports import Inspector, SimulationRefusedError
from looper.application.race import Race
from looper.application.restarting import restart_simulation
from looper.application.scenarios import Scenarios
from looper.application.signal_library import SignalLibrary
from looper.application.switching import Switching
from looper.application.triggers import Triggers
from looper.domain.model import (
    ActiveTimeModel,
    BootChain,
    Bus,
    BusMessage,
    CallTiming,
    Channel,
    ClockMode,
    Description,
    EventPage,
    Exchange,
    Findings,
    GraphProbe,
    Image,
    Life,
    LifeDump,
    MemoryUsage,
    Pin,
    Profile,
    RunStatus,
    Signal,
    SignalGraph,
    SignalGraphState,
    SignalModel,
    TimeModel,
    Variable,
    Watch,
    WatchFormat,
)
from looper.domain.model.call_sites import CallSite
from looper.domain.model.chain_blocks import ChainBlockState
from looper.domain.model.chain_runs import ChainExport, ChainRun
from looper.domain.model.dbc import DbcFile
from looper.domain.model.dma import DmaChannels
from looper.domain.model.event_recording import EventRecording
from looper.domain.model.footprint import Footprint
from looper.domain.model.interrupts import Interrupts
from looper.domain.model.module_usage import RunUsage
from looper.domain.model.packages import Packages
from looper.domain.model.pwm import PwmOutput, PwmOutputs


class Simulation(
    SignalLibrary,
    GraphSwitching,
    BoardReading,
    BenchMembership,
    BenchWiring,
    BenchPage,
    BreakoutAccess,
    BoardDebugging,
    DisplayReading,
    JournalReading,
    BusDecoding,
):
    """One running simulation, as a test sees it.

    Use it as a context manager, or call `close` when done: closing lets go
    of the connection and, for a simulation that was started for the test,
    stops it. `looper.attach_board` hands back one for a board at a debug
    probe: there the watches go through the probe and `target` says what
    the core does.
    """

    def __init__(self, inspector: Inspector, on_close: Callable[[], None] | None = None) -> None:
        self._inspector = inspector
        self._on_close = on_close
        self._description = inspector.describe()
        self._events = EventStream(inspector)
        self._triggers = Triggers(inspector)
        self._closed = False

    @property
    def description(self) -> Description:
        """What the server said about the simulation when it was reached."""
        return self._description

    @property
    def firmware_name(self) -> str:
        """What the firmware calls itself."""
        return self._description.firmware_name

    @property
    def clock_mode(self) -> ClockMode:
        """How the clock goes now: halted, paced or at full speed.

        Read from the simulation each time, because any client may switch it.
        """
        return self._inspector.run_state().clock_mode

    @property
    def definition_path(self) -> str:
        """The build definition the simulation was started with, if the server said."""
        return self._description.definition_path

    @property
    def simulated_seconds(self) -> float:
        """How much simulated time has passed."""
        return self._inspector.run_state().now_us / MICROSECONDS_PER_SECOND

    def run_state(self) -> RunStatus:
        """Where the clock is, how it goes, and where the recording stands.

        One reading of everything the server says about the run: the time,
        the clock mode, the recording epoch, the next event number -- a
        starting point for `exchanges(since=...)` -- and why the firmware is
        halted, when it is.
        """
        return self._inspector.run_state()

    @property
    def time_model(self) -> ActiveTimeModel | None:
        """The time model the simulation runs on, read from it each time.

        None from a server that predates time models. Its `summary_text` is
        the line to keep beside a measurement: two runs are comparable when
        it is the same.
        """
        return self._inspector.run_state().time_model

    @property
    def time_models(self) -> tuple[TimeModel, ...]:
        """The time models the simulation can restart with, as the server listed them."""
        return self._description.time_models

    def restart(
        self,
        *,
        time_model: str | None = None,
        time_params: Mapping[str, float] | None = None,
        from_definition: bool = False,
        rebuild: bool = False,
        counting: bool | None = None,
        timeout_s: float = 120.0,
    ) -> str:
        """Start the simulation again from 0 s, and wait until the new one answers.

        Without `time_model` the restart keeps the model running now, with
        its parameters, when it was chosen at a restart or by `looper.run`;
        otherwise it follows looper.toml. Another model needs no build. The
        recordings begin anew; watches and armed triggers are gone with the
        old simulation.

        Args:
            time_model: The model to restart on, such as ``"adaptive"``.
            time_params: Its parameters, such as ``{"max_step_us": 500}``;
                one left out takes its default. Only with `time_model`.
            from_definition: Restart on what looper.toml chooses.
            rebuild: Build first; the old simulation runs on meanwhile.
            counting: Restart with the counting build (True), which counts
                how often each line runs, or with the plain one (False); None
                keeps the running build's way. Another way than the running
                build's builds first, also without `rebuild`.
            timeout_s: How long the build and the restart may take.

        Returns:
            What the server says the restart did, such as ``Restarted at 0 s
            · same build · time model adaptive (was fixed 250 µs)``.

        Raises:
            ValueError: For `time_params` without `time_model`.
            SimulationRefusedError: If the server refused the model or a
                parameter; the simulation then runs on as it was.
            RebuildFailedError: If the build failed, a kind of the same; its
                `command` ends it when the project's packages are the cause.
            TimeoutError: If the new simulation did not answer in time.
        """
        if time_params and time_model is None:
            raise ValueError("time_params need a time_model to belong to")
        done = restart_simulation(
            self._inspector,
            rebuild=rebuild,
            time_model=time_model,
            time_params=time_params or {},
            from_definition=from_definition,
            timeout_s=timeout_s,
            counting=counting,
        )
        self._description = self._inspector.describe()
        self._events = EventStream(self._inspector)
        self._triggers = Triggers(self._inspector)
        return done

    def chains(self) -> tuple[ChainBlockState, ...]:
        """Every event block of the graph and of the Logic triggers, in the server's words.

        A block that does not run -- switched off, stopped by a problem --
        is listed too, with `ChainBlockState.problem` saying why.
        """
        return self._inspector.read_chains()

    def switch_chain(self, group: str, on: bool) -> None:  # noqa: FBT001
        """Switch one chain group on or off; switching on starts it afresh.

        Raises:
            SimulationRefusedError: If there is no such group, or no room for it.
            ProFeatureLockedError: If it is switched on and holds a part of
                looper Pro the server's licence does not unlock; the server's
                sentence says which. Switching it off is never refused so.
        """
        self._inspector.switch_chain(group, on)

    def run_until_chain(self, name: str, timeout_s: float = 10.0) -> ChainRun:
        """Run until the Sequence of a chain passes or fails, at most `timeout_s` simulated.

        `name` is the chain's (its group's) name or key. The result is true
        when the Sequence came to its end; `ChainRun.failure_text` says why
        not, in the server's words, or that time ran out.

        Raises:
            ValueError: If no chain of that name has a Sequence.
        """
        timeout_us = microseconds_of("timeout_s", timeout_s)
        return run_until_chain(self._inspector, name, timeout_us)

    def export_chain(self, group: str, run_for_s: float = 0.0) -> ChainExport:
        """One chain group as a pytest against this library, written by the server (looper Pro).

        A chain without a Sequence runs `run_for_s` in the test (0: the server's 10 s).

        Raises:
            ProFeatureLockedError: Without the licence.
            SimulationRefusedError: If there is no such group.
        """
        return self._inspector.export_chain(group, microseconds_of("run_for_s", run_for_s))

    def read_dbc(self, path: str | os.PathLike[str]) -> DbcFile:
        """A DBC file's CAN messages and their signals, read by the server.

        The path is on the server's disk. Reading is free; a file that cannot
        be read comes back with its ``problem`` and no messages.
        """
        return self._inspector.read_dbc(os.fspath(path))

    @property
    def triggers(self) -> Triggers:
        """The conditions the simulation watches for, shared with every client."""
        return self._triggers

    @property
    def ethernet(self) -> Ethernet:
        """The firmware's Ethernet bus: the frames that crossed it, and a frame for it.

        ``simulation.ethernet.frames(ethertype=0x99FE)`` reads what the
        firmware sent without a socket, so that two simulations never get in
        each other's way. With several such buses,
        ``simulation.ethernet.on("ETH1")`` is one of them.
        """
        return Ethernet(self._inspector)

    @property
    def architect(self) -> Architect:
        """What the Architect reads from the project's code (Pro).

        ``simulation.architect.stack().of("task/producer").worst_bytes`` is the
        most stack the code of that task can need; what it finds wrong is
        `findings`.
        """
        return Architect(self._inspector)

    @property
    def scenario(self) -> Scenarios:
        """The project's scenarios, run headless by the server beside this simulation.

        ``simulation.scenario.run("scenarios/x.toml")`` runs the file in an
        instance of the build of its own and waits for the server's verdict;
        this simulation stays where it is. `looper.scenario.run` does the same
        without a simulation of the test's own.
        """
        return Scenarios(self._inspector)

    @property
    def inputs(self) -> Inputs:
        """Faults at the pins and analog inputs the firmware reads.

        ``simulation.inputs.set_fault("POT", "SHORT_TO_GROUND")`` holds the
        input against every graph, signal and drive until ``clear_fault("POT")``.
        """
        return Inputs(self._inspector)

    @property
    def switching(self) -> Switching:
        """The switch networks of looper.toml: their state, paths, faults and events (stage D).

        ``simulation.switching.set_fault("SW1", "K12", "STUCK_CLOSED")``
        welds a relay for the session; ``simulation.expect().path("IN3",
        "OUT4").connected()`` judges a window as a scenario's run is judged.
        """
        return Switching(self._inspector, self._events)

    def expect(self) -> Expectations:
        """Begin declaring what should be true of the next stretch of the run."""
        return Expectations(self._inspector)

    def expect_used(self, name: str) -> RunUsage:
        """Expect that the run has used a module: one of its public functions ran (Pro).

        For a module that is linked and perhaps never used, after the
        scenario that should need it::

            with looper.run("looper.toml", virtual=True, counting=True) as simulation:
                simulation.advance(2.0)
                simulation.expect_used("general-nvm-storage")

        Unlike `expect`, which watches a window still to come, this judges
        the run up to now. `Architect.module_usage` gives the same as a
        reading, for every module at once.

        Args:
            name: A module's path from the source root, a part of it, or a
                layer, ``layer:bsp``; any module it means will do.

        Raises:
            AssertionError: If none was used, or the build does not count;
                the message is the server's.
            ValueError: For an empty name.
            ProFeatureLockedError: Without a licence for the Architect.
            SimulationRefusedError: For a name that means no module.
        """
        if not name:
            raise ValueError("expect_used needs a module's name")
        usage = self.architect.module_usage(name)
        if not usage.used:
            raise AssertionError(f"expected {name} to be used: {usage.failure_text}")
        return usage

    def advance(self, seconds: float) -> None:
        """Run a halted clock for a span of simulated time.

        Raises:
            SimulationRefusedError: If the clock is not halted; the message
                says why and what to do.
        """
        self.advance_microseconds(microseconds_of("seconds", seconds))

    def advance_microseconds(self, microseconds: int) -> None:
        """Run a halted clock for a span given in whole simulated microseconds.

        The same as `advance`, for a span that is awkward in seconds: a bit
        period, a sampling interval, a timeout the firmware counts in
        microseconds. Seconds go through a float and are rounded here, so a
        test that already knows the microseconds says them.

        Raises:
            SimulationRefusedError: If the clock is not halted; the message
                says why and what to do.
        """
        self._inspector.run_for(whole_number("microseconds", microseconds))

    def pace(self, ratio: float = 1.0) -> None:
        """Let the clock run by itself, at `ratio` times real time.

        The counterpart to `advance`: that one moves a halted clock by hand,
        this one hands it back to the simulation and says how fast it
        should go. Ten minutes of simulated time at `ratio` ten cost one
        minute of waiting, and the firmware runs on its own meanwhile - so
        anything that talks to it over a bus, a device scan included, keeps
        working.

        **A paced clock may slip.** When the computer cannot keep up, the
        simulation re-anchors and gives the owed time away; how much, it
        says in `RunStatus.slipped_us`. A measurement that counts on the
        pace reads that afterwards.

        Args:
            ratio: Multiple of real time; 1.0 is real time. Values below one
                run the simulation slower, which does not change what it
                computes - only how long the host waits for it.

        Raises:
            ValueError: For a ratio of zero or less. A clock that does not
                move is `hold`, and one that runs backwards is nothing.
            SimulationRefusedError: If the server declines the pace.
        """
        if ratio <= 0:
            raise ValueError(f"{ratio} is not a pace; to stop the clock, hold it")
        self._inspector.set_pace(ratio)

    def run_at_max(self) -> None:
        """Let the clock run as fast as the computer allows, with no pacing.

        What a long measurement wants when nothing outside the simulation
        has to keep step with it. Simulated time then runs away from real
        time by whatever the host manages, so a span is read from
        `simulated_seconds` and not from the host's clock.

        Raises:
            SimulationRefusedError: If the server declines.
        """
        self._inspector.run_at_max()

    def hold(self) -> None:
        """Stop the clock, so that it advances only on `advance`.

        The way back from `pace` and `run_at_max`. Without it a client that
        let the clock run could never use `advance` again.

        Raises:
            SimulationRefusedError: If the server declines.
        """
        self._inspector.hold()

    def read_events(self, since: int = 0) -> EventPage:
        """One page of the recorded event stream, from event number `since` on.

        Where the next page begins is the page's `next_event_seq`, never the
        length of the page: a page can be empty while more events follow.

        Raises:
            SimulationRefusedError: If another client cleared the recording
                while it was being read.
        """
        return self._events.read(since)

    def exchanges(self, since: int = 0) -> Iterator[Exchange]:
        """Every recorded exchange from event number `since` on, oldest first.

        Reads on until the stream has been read to its present end, so a
        test that let time pass on a halted clock walks exactly the traffic of
        the recording. Each exchange carries its `event_seq`; keep the last
        one and ask again from one beyond it to go on where this left off.

        Raises:
            SimulationRefusedError: If another client cleared the recording
                while it was being read.
        """
        return self._events.exchanges(since)

    def clear_recordings(self) -> None:
        """Throw away the recorded events and begin the next recording.

        What a test wants between two phases: let the first one happen, then
        clear, so that what is read afterwards is the second phase alone.
        Event numbers keep counting across the clear, so one held from
        before the clear still says where to go on.

        The clearing reaches every client of the simulation, a window
        included: there is one simulation and one recording.

        Raises:
            SimulationRefusedError: If another client cleared in the moment
                between reading the epoch and asking.
        """
        self._inspector.clear_recordings(self._inspector.run_state().epoch)

    def clear_measurements(self) -> None:
        """Begin the call counts, the profile and the heap figures again."""
        self._inspector.clear_measurements()

    def timings(self) -> tuple[CallTiming, ...]:
        """How often each adapter function was called since the last clearing."""
        return self._inspector.read_timings()

    def memory(self) -> MemoryUsage:
        """The heap and the deepest the stack went.

        Raises:
            SimulationRefusedError: If the build cannot be read; the message
                says why.
        """
        return self._inspector.read_memory()

    def profile(self) -> Profile:
        """Where the simulation spent its time, function by function, since the last clearing.

        Clear the measurements first, with `clear_measurements`, to profile
        one phase of a test alone. In a build that is not woven for
        profiling every figure is zero; `Profile.is_profiling` says so.
        """
        return self._inspector.read_profile()

    def findings(self, wait_seconds: float = 60.0) -> Findings:
        """What the architecture analysis found in the project's code.

        Waits up to `wait_seconds` for the analysis to have read every
        file, since some findings are only looked for then; what comes back
        says in `is_complete` whether it got that far.

        Raises:
            ProFeatureLockedError: Without a licence for the Architect.
            SimulationRefusedError: If the server does not analyse the
                project's code: it does when `looper-srv run` or
                `looper-srv inspect` was started from a looper.toml whose
                sources it can read.
        """
        return complete(self._inspector.read_findings, wait_seconds)

    def packages(self) -> Packages:
        """The packages the project takes components, models and profiles from.

        ``simulation.packages().state == "fits"`` says that the next build
        finds every one as looper.lock has it; otherwise `Packages.problem`
        and `Packages.command` say what is wrong and what to type. It reads
        the server's disk alone and fetches nothing.

        Raises:
            SimulationUnreachableError: If the server is older than packages
                and does not serve the call.
        """
        return self._inspector.read_packages()

    def pins(self) -> tuple[Pin, ...]:
        """Every pin the firmware registered, with its level now."""
        return self._inspector.read_pins()

    def channels(self) -> tuple[Channel, ...]:
        """Every analog channel, with its value now.

        Those the firmware registered, and behind them the signals a decoder
        reads out of a bus (`add_bus_decoder`), each called ``Message.Signal``.
        """
        return self._inspector.read_channels()

    def buses(self) -> tuple[Bus, ...]:
        """Every bus the simulation models."""
        return self._inspector.read_buses()

    def pin(self, name: str) -> Pin:
        """The pin the firmware calls `name`, as it is now.

        Raises:
            SimulationRefusedError: If there is none; the message lists the names there are.
        """
        return _named(self.pins(), name, "pin")

    def channel(self, name: str) -> Channel:
        """The analog channel the firmware calls `name`, as it is now.

        Raises:
            SimulationRefusedError: If there is none; the message lists the names there are.
        """
        return _named(self.channels(), name, "channel")

    def bus(self, name: str) -> Bus:
        """The bus the firmware calls `name`.

        Raises:
            SimulationRefusedError: If there is none; the message lists the names there are.
        """
        return _named(self.buses(), name, "bus")

    def call_sites(self, call_sites: Iterable[int]) -> dict[int, CallSite]:
        """The line of code behind each call site of the event stream, by its address.

        A pin change, a call and an exchange carry the firmware's line that
        caused them as `call_site`, a link-time address; this names it:
        ``simulation.call_sites([change.call_site])[change.call_site].place_text``
        is ``app.c:73 in led_toggle()``. 0, the call site nobody knows, and
        an address the build cannot name are left out.

        Raises:
            SimulationRefusedError: If there is no simulation, or the server
                does not name call sites.
        """
        return call_sites_by_address(self._inspector, call_sites)

    def pwms(self) -> PwmOutputs:
        """Every PWM output of contract.toml with its state now, in the contract's order.

        Raises:
            SimulationRefusedError: If the simulation has no PWM outputs.
        """
        return pulses.read_outputs(self._inspector, self._description)

    def pwm(self, name: str) -> PwmOutput:
        """The PWM output contract.toml calls `name`, as it is now: ``.duty``, ``.text``, ...

        Raises:
            SimulationRefusedError: If the simulation has no PWM outputs, or
                none of that name; the message lists the names there are.
        """
        return pulses.output_named(self.pwms(), name)

    def toggle_pin(self, pin_id: int) -> str:
        """Drive the opposite of the level a pin is at now, and say which.

        The simulation does the toggling, so two clients cannot both toggle
        to high.

        Raises:
            SimulationRefusedError: If the pin is unknown or the firmware
                drives it, or the signal graph drives it: the graph comes
                first, and the toggle does nothing while it does.
        """
        return self._inspector.toggle_pin(pin_id)

    def apply_signal(self, channel_id: int, signal: Signal) -> None:
        """Install a generated signal on an analog input.

        Raises:
            SimulationRefusedError: If the channel is not an input.
        """
        self._inspector.apply_signal(channel_id, signal)

    def apply_signal_graph(self, graph: SignalGraph) -> None:
        """Drive analog inputs and input pins from a graph of signals, models among them.

        The graph replaces whatever graph ran before, for every client; an
        input it no longer drives goes back to its own signal, and a pin it
        no longer drives keeps its last level. Applying an empty
        `SignalGraph` removes the graph.

        Raises:
            SimulationRefusedError: If the graph does not hold together, a
                model is unknown or does not fit its inputs, a target is not
                an input, or a comparator's hysteresis is negative; the
                message is the server's sentence.
        """
        self._inspector.apply_signal_graph(graph)

    def set_graph_value(self, node: str, value: float) -> None:
        """Give a value node of the applied graph a new value, without applying it again.

        A model the node gives a parameter to is made again with the value
        and keeps its state.

        Raises:
            SimulationRefusedError: If the graph has no value node `node`, or
                the value is outside the limits of a parameter it gives.
        """
        self._inspector.set_graph_value(node, value)

    def signal_graph(self) -> SignalGraphState:
        """The applied graph as the simulation reports it now.

        Its probes with their trace channels, the input pins it drives with
        the level each is held at and how exact its edges are, and its
        comparators. Empty when no graph is applied.
        """
        return self._inspector.read_signal_graph()

    def probe(self, name: str) -> GraphProbe:
        """The probe of the applied graph that `name` names, with its trace channel.

        An expectation on a channel takes it like any other:
        ``check.channel(probe.channel_id, probe.name).stays_between(...)``.

        Raises:
            SimulationRefusedError: If there is none; the message lists the names there are.
        """
        return _named(self.signal_graph().probes, name, "probe", "the applied graph has")

    def models(self) -> tuple[SignalModel, ...]:
        """The models the project offers the signal graph, read afresh from its files.

        Raises:
            SimulationRefusedError: If the simulation knows of nowhere to find models.
        """
        return self._inspector.list_models()

    def model(self, name: str) -> SignalModel:
        """The model the project offers under `name`, with its inputs, outputs and parameters.

        Raises:
            SimulationRefusedError: If there is none; the message lists the names there are.
        """
        return _named(self.models(), name, "model", "the project offers")

    def send_bus_message(self, message: BusMessage) -> None:
        """Put one message on a bus.

        A message longer than the bus carries is refused here rather than
        sent: cut short on the way, it would arrive as a different message.

        Raises:
            SimulationRefusedError: If the bus takes no messages, or the
                message is longer than one message on it may be.
        """
        self._refuse_if_too_long(message)
        self._inspector.send_bus_message(message)

    def _refuse_if_too_long(self, message: BusMessage) -> None:
        """Refuse a payload longer than the bus says one message carries."""
        bus = next((one for one in self.buses() if one.bus_id == message.bus_id), None)
        if bus is None or bus.max_payload_bytes == 0:
            return
        if len(message.payload) <= bus.max_payload_bytes:
            return
        raise SimulationRefusedError(
            f"{bus.name} carries at most {bus.max_payload_bytes} bytes in one message, "
            f"and this one has {len(message.payload)}; send it as several"
        )

    def variables(self) -> tuple[Variable, ...]:
        """The catalogue of the firmware's variables.

        Raises:
            SimulationRefusedError: If the build could not be read; the message says why.
        """
        return self._inspector.list_variables()

    def watch_variable(self, variable_id: int, *, format: WatchFormat = "natural") -> Watch:  # noqa: A002
        """Begin sampling a variable from the catalogue, its value written in `format`.

        `format` is ``natural`` (as its type reads), ``decimal``, ``hex``,
        ``binary`` or ``char``; only `display_value` follows it, `value`
        stays the number (looper-srv#10).

        Raises:
            SimulationRefusedError: If the catalogue has no such variable, or
                its type cannot be shown in `format`.
        """
        watch = self._inspector.watch_variable(variable_id)
        if format == "natural":
            return watch
        return self._inspector.format_watch(watch.channel_id, format)

    def format_watch(self, channel_id: int, format: WatchFormat) -> Watch:  # noqa: A002 - the contract's word
        """Write a watch's value in another format from now on; its samples stay numbers.

        Raises:
            SimulationRefusedError: If there is no such watch, or its type
                cannot be shown so; the message says what to choose instead.
        """
        return self._inspector.format_watch(channel_id, format)

    def footprint(self) -> Footprint:
        """The firmware's size on the target, from the cross ELF ``[target] elf`` names.

        One that is not `available` says why in `unavailable_text`, with the
        key to set (looper-srv#12).
        """
        return self._inspector.read_footprint()

    def write_variable(self, channel_id: int, value: float) -> None:
        """Store a value in a watched variable.

        On a board at a probe the same call writes the chip's RAM (looper
        Pro); a global in flash, or a bit field while the core runs, is
        refused with the server's sentence.

        Raises:
            SimulationRefusedError: If the watch is unknown or not writable.
        """
        self._inspector.write_variable(channel_id, value)

    def remove_watch(self, channel_id: int) -> None:
        """Stop sampling a watched variable."""
        self._inspector.remove_watch(channel_id)

    def watches(self) -> tuple[Watch, ...]:
        """Every variable being sampled, with its value now."""
        return self._inspector.read_watches()

    def reset(self, cause: str = "pin") -> None:
        """Reset the firmware from outside: ``pin``, ``power-on`` or ``brown-out``.

        A reset is not a restart: the firmware begins a new boot, simulated
        time and the recording go on, and watches and triggers are set
        again. A halted clock resets at its next run.

        Raises:
            ValueError: If the word is no cause of a reset at all.
            SimulationRefusedError: If the server refuses the cause, as it
                does ``software`` and ``watchdog``.
        """
        self._inspector.reset_firmware(cause)

    def lives(self) -> tuple[Life, ...]:
        """Every boot of the firmware in this run, the one running now last."""
        return self._inspector.read_lives().lives

    def life(self, number: int) -> LifeDump:
        """What a boot that ended left behind: its heap book and its profile.

        Raises:
            SimulationRefusedError: If there is no such boot, it runs now, or
                it is no longer kept.
        """
        return self._inspector.read_life_dump(number)

    def interrupts(self) -> Interrupts:
        """The firmware's interrupt sources with what they did in this boot, and the lock."""
        return self._inspector.read_interrupts()

    def race(self, source: str) -> Race:
        """The race mode on a source for a with block: pended at each point in turn (Pro).

        Raises:
            KeyError: If there is no source of that name.
        """
        return Race(self._inspector, self._inspector.read_interrupts().source(source).source_id)

    def dma(self) -> DmaChannels:
        """The firmware's DMA channels: where each transfer stands and what it moved."""
        return self._inspector.read_dma()

    def raise_interrupt(self, source: str, after_us: int = 0) -> None:
        """Pend a source: set it pending, as NVIC_SetPendingIRQ does, now or so long from now.

        Args:
            source: Its name in contract.toml, such as EXTI0.
            after_us: Simulated microseconds from now; 0 pends it at once.

        Raises:
            KeyError: If there is no source of that name.
            SimulationRefusedError: If the server refuses it.
        """
        source_id = self._inspector.read_interrupts().source(source).source_id
        self._inspector.raise_interrupt(source_id, whole_number("after_us", after_us))

    def record_events(
        self,
        interrupts: Mapping[str, str] | None = None,
        dma: Mapping[str, str] | None = None,
        *,
        interrupt_ring: int = 0,
        dma_ring: int = 0,
    ) -> None:
        """Say which interrupt and DMA events go into the stream, in place of looper.toml's.

        Nothing of a source or channel is recorded unless it is named, so
        that a source at bus speed does not flood the stream; its counts are
        kept anyway. A check of a source (`expect().interrupt(...)`) asks for
        what it needs itself.

        Args:
            interrupts: A source's name in contract.toml (or ``"*"`` for the
                rest) and ``"off"``, ``"summary"`` (one event per ISR) or
                ``"detailed"`` (pending, entered and left).
            dma: A channel's name (or ``"*"``) and its mode; ``"summary"``
                leaves out the halves.
            interrupt_ring: Events the interrupt ring holds; 0 keeps it.
            dma_ring: Events the DMA ring holds; 0 keeps it.

        Raises:
            ValueError: If a mode is none of the three.
            SimulationRefusedError: If the server refuses it: a name
                contract.toml does not list, or a ring above 1048576 events.

        Example:
            simulation.record_events({"*": "summary", "SPI1_RX_TC": "off"}, {"SPI1_RX": "summary"})
        """
        recording = EventRecording(
            interrupts=dict(interrupts or {}),
            dma=dict(dma or {}),
            interrupt_ring=interrupt_ring,
            dma_ring=dma_ring,
        )
        self._inspector.set_event_recording(recording)

    def retained(self) -> Retained:
        """The retained memory, which survives a reset."""
        return Retained(self._inspector)

    def flash(self) -> Flash:
        """The simulated flash."""
        return Flash(self._inspector)

    def images(self) -> tuple[Image, ...]:
        """Every image of the project in every variant (Pro).

        Raises:
            ProFeatureLockedError: Without a licence for the bootloader.
        """
        return self._inspector.read_images()

    def boot_chains(self) -> tuple[BootChain, ...]:
        """The run's boots as boot chains: the stages each start of the board went through (Pro)."""
        return self._inspector.read_boot_chains()

    def power_cut(
        self,
        after_bytes: int | None = None,
        during: str = "flash.write",
        off_for_us: int = 0,
        seed: int = 0,
    ) -> None:
        """Cut the power now, or after the firmware programs so many more bytes (Pro).

        The word in flight when it goes is left partly programmed, the bits
        chosen by the seed; the board stays off for ``off_for_us`` and comes
        back with a power-on.

        Raises:
            ValueError: If ``during`` is not ``flash.write``, ``flash.erase`` or ``any``.
        """
        self._inspector.cut_power(after_bytes, during, off_for_us, seed)

    def disarm_power_cut(self) -> None:
        """Take an armed power cut back (Pro)."""
        self._inspector.cut_power(None, "any", 0, 0, disarm=True)

    def otp(self) -> Otp:
        """The one-time-programmable memory (Pro)."""
        return Otp(self._inspector)

    def close(self) -> None:
        """Let go of the simulation. Closing twice is allowed."""
        if self._closed:
            return
        self._closed = True
        self._inspector.close()
        if self._on_close is not None:
            self._on_close()

    def __enter__(self) -> Simulation:
        return self

    def __exit__(
        self,
        exception_type: type[BaseException] | None,
        exception: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()


def _named[Named: (Pin, Channel, Bus, SignalModel, GraphProbe)](
    things: tuple[Named, ...], name: str, kind: str, whose: str = "the firmware registered"
) -> Named:
    """The one thing called `name`, or a refusal that says what there is."""
    for thing in things:
        if thing.name == name:
            return thing
    known = ", ".join(sorted(thing.name for thing in things)) or "none at all"
    raise SimulationRefusedError(f"{whose} no {kind} named {name!r}; it has {known}")
