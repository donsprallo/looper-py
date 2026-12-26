"""A stand-in for a simulation, answering from what a test put into it.

It remembers what it was asked to do, so a test can say both what the
simulation answered and what was asked of it.
"""

from __future__ import annotations

from dataclasses import replace

from architect_doubles import ScriptedArchitect
from bench_doubles import ScriptedBench
from board_debug_doubles import ScriptedBoardDebug
from board_doubles import ScriptedBoard
from breakout_doubles import ScriptedBreakouts
from bus_decoder_doubles import ScriptedBusDecoders
from call_site_doubles import ScriptedCallSites
from chain_doubles import ScriptedChains
from chip_register_doubles import ScriptedChipRegisters
from display_doubles import ScriptedDisplays
from ethernet_doubles import ScriptedEthernet
from input_fault_doubles import ScriptedInputFaults
from interrupt_doubles import ScriptedInterrupts
from journal_doubles import ScriptedJournal
from life_doubles import ScriptedLives
from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model import (
    Bus,
    BusMessage,
    CallTiming,
    Channel,
    ClockMode,
    Description,
    EventPage,
    Exchange,
    Findings,
    MemoryUsage,
    Pin,
    Profile,
    RunStatus,
    Sample,
    Signal,
    SignalGraph,
    SignalGraphState,
    SignalModel,
    Starters,
    TableFile,
    Trigger,
    TriggerMode,
    TriggerRequest,
    TriggerState,
    Variable,
    Watch,
)
from looper.domain.model.event_loss import EventLoss
from looper.domain.model.rtt import RttBytes
from package_doubles import ScriptedPackages
from pwm_doubles import ScriptedPwms
from restart_doubles import ScriptedRestarts
from scenario_doubles import ScriptedScenarios
from switching_doubles import ScriptedSwitching
from target_view_doubles import ScriptedTargetViews

#: How many events one page of the stream holds, so that paging is exercised.
PAGE_SIZE = 2


class ScriptedInspector(
    ScriptedLives,
    ScriptedInterrupts,
    ScriptedChains,
    ScriptedRestarts,
    ScriptedPwms,
    ScriptedBoard,
    ScriptedBench,
    ScriptedBreakouts,
    ScriptedTargetViews,
    ScriptedCallSites,
    ScriptedBoardDebug,
    ScriptedScenarios,
    ScriptedChipRegisters,
    ScriptedSwitching,
    ScriptedInputFaults,
    ScriptedDisplays,
    ScriptedJournal,
    ScriptedArchitect,
    ScriptedPackages,
    ScriptedEthernet,
    ScriptedBusDecoders,
    Inspector,
):
    """Answers from fixed state and writes down every request."""

    def __init__(self, clock_mode: ClockMode = ClockMode.HELD) -> None:
        ScriptedLives.__init__(self)
        ScriptedInterrupts.__init__(self)
        ScriptedChains.__init__(self)
        ScriptedRestarts.__init__(self)
        ScriptedPwms.__init__(self)
        ScriptedBoard.__init__(self)
        ScriptedBench.__init__(self)
        ScriptedBreakouts.__init__(self)
        ScriptedTargetViews.__init__(self)
        ScriptedCallSites.__init__(self)
        ScriptedBoardDebug.__init__(self)
        ScriptedScenarios.__init__(self)
        ScriptedChipRegisters.__init__(self)
        ScriptedSwitching.__init__(self)
        ScriptedInputFaults.__init__(self)
        ScriptedDisplays.__init__(self)
        ScriptedJournal.__init__(self)
        ScriptedArchitect.__init__(self)
        ScriptedPackages.__init__(self)
        ScriptedEthernet.__init__(self)
        ScriptedBusDecoders.__init__(self)
        self.description = Description(
            contract_version=3, firmware_name="blinky", capabilities=("pwm", "pin_measure")
        )
        self.run = RunStatus(now_us=0, clock_mode=clock_mode, epoch=1, next_event_seq=0)
        self.samples: tuple[Sample, ...] = ()
        self.exchanges: tuple[Exchange, ...] = ()
        self.timings: tuple[CallTiming, ...] = ()
        self.memory: MemoryUsage | None = MemoryUsage()
        self.profile = Profile()
        self.findings: list[Findings] | None = [Findings(is_complete=True)]
        self.models: tuple[SignalModel, ...] | None = ()
        self.graphs: list[SignalGraph] = []
        self.graph_state = SignalGraphState()
        self.graph_values: list[tuple[str, float]] = []
        self.tables: dict[str, TableFile] = {}
        self.table_asks: list[tuple[str, int, float, bool, str]] = []
        self.starter_list = Starters()
        self.pins: tuple[Pin, ...] = ()
        self.channels: tuple[Channel, ...] = ()
        self.buses: tuple[Bus, ...] = ()
        self.asked: list[str] = []
        self.refusal: str | None = None
        self.empty_pages = 0
        self.polls_before_the_log_catches_up = 0
        self.log_is_stuck = False
        self.lost_events = 0
        self.epoch_changes_while_reading = False
        self.reads = 0
        self.toggled: list[int] = []
        self.signals: list[tuple[int, Signal]] = []
        self.messages: list[BusMessage] = []
        self.variables: tuple[Variable, ...] = ()
        self.watches: list[Watch] = []
        self.written: list[tuple[int, float]] = []
        self.triggers: dict[int, Trigger] = {}
        self.armed: list[TriggerRequest] = []
        self.closed = 0

    def describe(self) -> Description:
        return self.description

    def read_events(self, epoch: int, from_event_seq: int) -> EventPage:
        self.reads += 1
        self.asked.append(f"read events epoch {epoch} from {from_event_seq}")
        merged: tuple[Sample | Exchange | RttBytes, ...] = (
            *self.samples,
            *self.exchanges,
            *self.rtt_bytes,
        )
        events = sorted(merged, key=lambda one: one.event_seq)
        if self.reads <= self.empty_pages:
            return self._page((), from_event_seq + 1)
        page = tuple(one for one in events if one.event_seq >= from_event_seq)[:PAGE_SIZE]
        next_event_seq = page[-1].event_seq + 1 if page else from_event_seq
        return self._page(page, next_event_seq)

    def _page(
        self, events: tuple[Sample | Exchange | RttBytes, ...], next_event_seq: int
    ) -> EventPage:
        caught_up = self.reads > self.polls_before_the_log_catches_up and not self.log_is_stuck
        return EventPage(
            samples=tuple(one for one in events if isinstance(one, Sample)),
            exchanges=tuple(one for one in events if isinstance(one, Exchange)),
            next_event_seq=next_event_seq,
            sim_now_us=self.run.now_us if caught_up else 0,
            lost=EventLoss(in_the_ring=self.lost_events if self.reads == 1 else 0),
            epoch_changed=self.epoch_changes_while_reading,
            pwm_changes=self.pwm_changes if self.reads == 1 else (),
            pin_changes=self.pin_changes if self.reads == 1 else (),
            rtt=tuple(one for one in events if isinstance(one, RttBytes)),
            switching_marks=self.switching_marks if self.reads == 1 else (),
        )

    def read_timings(self) -> tuple[CallTiming, ...]:
        return self.timings

    def read_memory(self) -> MemoryUsage:
        if self.memory is None:
            raise SimulationRefusedError("the build cannot be read")
        return self.memory

    def read_profile(self) -> Profile:
        self.asked.append("read profile")
        return self.profile

    def read_findings(self) -> Findings:
        """The next of the scripted answers, the last one again once they run out."""
        if self.findings is None:
            raise SimulationRefusedError("this server does not read the project's code")
        self.asked.append("read findings")
        return self.findings.pop(0) if len(self.findings) > 1 else self.findings[0]

    def read_pins(self) -> tuple[Pin, ...]:
        return self.pins

    def read_channels(self) -> tuple[Channel, ...]:
        return self.channels

    def read_buses(self) -> tuple[Bus, ...]:
        return self.buses

    def run_state(self) -> RunStatus:
        if self.time_model_now is not None:
            return replace(self.run, time_model=self.time_model_now)
        return self.run

    def run_for(self, microseconds: int) -> RunStatus:
        if self.run.clock_mode is not ClockMode.HELD:
            raise SimulationRefusedError("the clock runs in real time and cannot be advanced")
        self.asked.append(f"advance {microseconds}")
        self.run = replace(self.run, now_us=self.run.now_us + microseconds)
        return self.run

    def set_pace(self, ratio: float) -> RunStatus:
        self.asked.append(f"pace {ratio}")
        self.run = replace(self.run, clock_mode=ClockMode.PACED, pace_ratio=ratio)
        return self.run

    def run_at_max(self) -> RunStatus:
        self.asked.append("max speed")
        self.run = replace(self.run, clock_mode=ClockMode.MAX, pace_ratio=0.0)
        return self.run

    def hold(self) -> RunStatus:
        self.asked.append("hold")
        self.run = replace(self.run, clock_mode=ClockMode.HELD, pace_ratio=0.0)
        return self.run

    def clear_recordings(self, epoch: int) -> None:
        self.asked.append(f"clear recordings epoch {epoch}")
        if self.refusal is not None:
            raise SimulationRefusedError(self.refusal)
        self.run = replace(self.run, epoch=epoch + 1)

    def clear_measurements(self) -> None:
        self.asked.append("clear measurements")

    def toggle_pin(self, pin_id: int) -> str:
        pin = next((one for one in self.pins if one.pin_id == pin_id), None)
        if pin is None:
            raise SimulationRefusedError("unknown pin, or the pin is an output")
        self.toggled.append(pin_id)
        return "low" if pin.level == "high" else "high"

    def apply_signal(self, channel_id: int, signal: Signal) -> None:
        self.signals.append((channel_id, signal))

    def apply_signal_graph(self, graph: SignalGraph) -> None:
        if self.refusal is not None:
            raise SimulationRefusedError(self.refusal)
        self.graphs.append(graph)

    def set_graph_value(self, node: str, value: float) -> None:
        if self.refusal is not None:
            raise SimulationRefusedError(self.refusal)
        self.graph_values.append((node, value))

    def read_signal_graph(self) -> SignalGraphState:
        return self.graph_state

    def read_table(
        self, path: str, value_column: int, max_error: float, keep_every_point: bool, unit: str
    ) -> TableFile:
        self.table_asks.append((path, value_column, max_error, keep_every_point, unit))
        return self.tables.get(path, TableFile(path, problem_text=f"{path} does not exist."))

    def list_starters(self) -> Starters:
        return self.starter_list

    def list_models(self) -> tuple[SignalModel, ...]:
        if self.models is None:
            raise SimulationRefusedError("This simulation has no models directory")
        return self.models

    def send_bus_message(self, message: BusMessage) -> None:
        self.messages.append(message)

    def list_variables(self) -> tuple[Variable, ...]:
        return self.variables

    def watch_variable(self, variable_id: int) -> Watch:
        variable = next((one for one in self.variables if one.variable_id == variable_id), None)
        if variable is None:
            raise SimulationRefusedError(f"the catalogue has no variable {variable_id}")
        watch = Watch(
            channel_id=100 + len(self.watches),
            path=variable.path,
            name=variable.name,
            encoding=variable.encoding,
            byte_width=variable.byte_width,
            runtime_address=variable.runtime_address,
            is_writable=variable.is_writable,
            value=0.0,
        )
        self.watches.append(watch)
        return watch

    def write_variable(self, channel_id: int, value: float) -> None:
        self.written.append((channel_id, value))

    def remove_watch(self, channel_id: int) -> None:
        self.watches = [one for one in self.watches if one.channel_id != channel_id]

    def read_watches(self) -> tuple[Watch, ...]:
        return tuple(self.watches)

    def arm_trigger(self, request: TriggerRequest, armed_by: str) -> Trigger:
        if self.refusal is not None:
            raise SimulationRefusedError(self.refusal)
        self.armed.append(request)
        trigger = Trigger(
            trigger_id=len(self.triggers) + 1,
            label=request.label,
            description="a condition",
            state=TriggerState.ARMED,
            mode=request.mode,
            armed_at_us=self.run.now_us,
            armed_by=armed_by,
        )
        self.triggers[trigger.trigger_id] = trigger
        return trigger

    def disarm_trigger(self, trigger_id: int, by_client: str) -> Trigger:
        if trigger_id not in self.triggers:
            raise SimulationRefusedError(f"no armed trigger {trigger_id}")
        disarmed = replace(
            self.triggers[trigger_id], state=TriggerState.DISARMED, disarmed_by=by_client
        )
        self.triggers[trigger_id] = disarmed
        return disarmed

    def read_triggers(self) -> tuple[Trigger, ...]:
        return tuple(self.triggers.values())

    def fire(self, trigger_id: int, at_us: int) -> None:
        """Have a trigger fire, as the simulation would; a SINGLE one then holds."""
        trigger = self.triggers[trigger_id]
        single = trigger.mode is TriggerMode.SINGLE
        self.triggers[trigger_id] = replace(
            trigger,
            state=TriggerState.HELD if single else TriggerState.ARMED,
            fires=trigger.fires + 1,
            last_fired_at_us=at_us,
        )

    def close(self) -> None:
        self.closed += 1
