"""The gRPC adapter against a real server in this process.

The server answers from a script rather than from a simulation, so what is
checked is the adapter's half: the calls it makes, how the messages become
values of the domain, and how a failure becomes one of the port's two.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import (
    BusMessage,
    ClockMode,
    ContractMismatchError,
    Signal,
    SimulationRefusedError,
    SimulationUnreachableError,
)
from looper.domain.model.event_loss import EventLoss
from looper.domain.model.halt import Halt
from looper.infrastructure import grpc_inspector
from looper.infrastructure.boot_translation import chains_of
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector
from looper.infrastructure.life_translation import life_of
from looper.infrastructure.translation import buses_of, description_of, run_status_of
from looper.starting import connect


def _control_said(request: Any) -> str:
    """Which of the run controls the client sent.

    The message is a `oneof`, so the field that is set is the request: a
    client that named none, or two, would show up here as something other
    than what the test expects.
    """
    chosen = request.WhichOneof("op")
    if chosen == "run_for_us":
        return f"run for {request.run_for_us}"
    if chosen == "pace_ratio":
        return f"pace {request.pace_ratio}"
    return str(chosen).replace("_", " ")


A_VARIABLE = contract.VariableView(
    variable_id=7,
    path="config.gain",
    name="gain",
    encoding="uint",
    byte_width=1,
    runtime_address=0x2000,
    is_writable=True,
    display_type="uint 1 B",
    display_address="0x2000",
)

A_WATCH = contract.WatchView(
    channel_id=100,
    path="config.gain",
    name="gain",
    encoding="uint",
    byte_width=1,
    runtime_address=0x2000,
    is_writable=True,
    value=3.0,
    display_value="3",
    range_text="uint8, 0 to 255",
)


REFUSED_BY_THE_CLOCK = contract.Ack(
    refusal=contract.REFUSAL_INVALID,
    refusal_text="the clock runs in real time and cannot be advanced",
)


class ScriptedServicer(service.InspectorServicer):  # type: ignore[misc]
    """Answers a handful of calls and remembers what it was asked."""

    def __init__(self) -> None:
        self.asked: list[str] = []
        self.signal: contract.SignalRequest | None = None
        self.bus_request: contract.BusMessageRequest | None = None
        self.written: contract.VariableWrite | None = None
        self.catalogue = contract.VariableCatalogue(variables=[A_VARIABLE])
        self.run_ack = contract.Ack()
        self.runs_still_under_way = 0
        self.reply_ack = contract.Ack()
        self.exchange = contract.Exchange(
            bus_id=5,
            start_us=240_000,
            end_us=250_000,
            direction=contract.DIRECTION_INBOUND,
            address_value=0x123,
            payload=b"\x01\x02\x03\x04",
            payload_length=4,
            accepted=False,
        )
        self.lost = [contract.Lost(from_event_seq=3, to_event_seq=5)]
        self.reset_causes: list[int] = []

    def ResetFirmware(self, request: Any, context: Any) -> contract.Ack:
        self.reset_causes.append(request.cause)
        return contract.Ack()

    def Describe(self, request: Any, context: Any) -> contract.Description:
        return contract.Description(
            contract_version=contract.CONTRACT_VERSION_CURRENT,
            firmware_name="blinky",
            definition_path="/projects/blinky/looper.toml",
        )

    def ObserveRun(self, request: Any, context: Any) -> contract.RunState:
        self.asked.append("observe run")
        under_way = self.runs_still_under_way
        self.runs_still_under_way = max(0, under_way - 1)
        return contract.RunState(
            now_us=500_000,
            mode=contract.CLOCK_MODE_PACED,
            epoch=2,
            next_event_seq=9,
            target_us=600_000 if under_way else 0,
            pace_ratio=10.0,
            behind_us=120,
            slipped_us=4_000,
        )

    def ControlRun(self, request: Any, context: Any) -> contract.RunReply:
        self.asked.append(_control_said(request))
        state = contract.RunState(target_us=600_000 if self.runs_still_under_way else 0)
        return contract.RunReply(ack=self.run_ack, state=state)

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        self.asked.append(
            f"events epoch {request.epoch} from {request.from_event_seq} "
            f"kinds {list(request.filter.kinds)}"
        )
        sample = contract.Event(
            event_seq=7, sim_us=500_000, sample=contract.Sample(channel_id=1, value=2.0)
        )
        pin = contract.Event(event_seq=8, sim_us=500_001, pin=contract.PinChange(pin_id=1))
        exchange = contract.Event(event_seq=9, sim_us=250_000, exchange=self.exchange)
        return contract.EventBatch(
            epoch=2,
            events=[sample, pin, exchange],
            lost=self.lost,
            next_event_seq=10,
            sim_now_us=500_000,
            epoch_changed=True,
        )

    def ClearRecordings(self, request: Any, context: Any) -> contract.Ack:
        self.asked.append(f"clear epoch {request.epoch}")
        return self.reply_ack

    def DrivePin(self, request: Any, context: Any) -> contract.PinDriven:
        self.asked.append(f"drive pin {request.pin_id} {request.WhichOneof('level')}")
        return contract.PinDriven(ack=self.reply_ack, high=True)

    def ObserveTimings(self, request: Any, context: Any) -> contract.TimingReportView:
        return contract.TimingReportView(
            entries=[
                contract.CallTimingView(function="adapter_gpio_write", calls=4, origin="adapter"),
                contract.CallTimingView(function="app_run", calls=9, origin="firmware"),
            ]
        )

    def ObserveMemory(self, request: Any, context: Any) -> contract.MemoryView:
        context.abort(grpc.StatusCode.FAILED_PRECONDITION, "the build cannot be read")
        raise AssertionError("abort raises")

    def ObserveBuses(self, request: Any, context: Any) -> contract.BusList:
        context.abort(grpc.StatusCode.UNAVAILABLE, "the simulation closed the channel")
        raise AssertionError("abort raises")

    def ApplySignal(self, request: Any, context: Any) -> contract.Ack:
        self.signal = request
        return self.reply_ack

    def SendBusMessage(self, request: Any, context: Any) -> contract.BusMessageReply:
        self.bus_request = request
        return contract.BusMessageReply(ack=self.reply_ack, summary="701 - 1 bytes")

    def ListVariables(self, request: Any, context: Any) -> contract.VariableCatalogue:
        return self.catalogue

    def WatchVariable(self, request: Any, context: Any) -> contract.WatchStarted:
        self.asked.append(f"watch {request.variable_id}")
        return contract.WatchStarted(watch=A_WATCH, ack=self.reply_ack)

    def WriteVariable(self, request: Any, context: Any) -> contract.Ack:
        self.written = request
        return self.reply_ack

    def RemoveWatch(self, request: Any, context: Any) -> contract.Ack:
        self.asked.append(f"remove watch {request.channel_id}")
        return self.reply_ack

    def ObserveWatches(self, request: Any, context: Any) -> contract.WatchList:
        return contract.WatchList(watches=[A_WATCH])


@pytest.fixture
def servicer() -> ScriptedServicer:
    return ScriptedServicer()


@pytest.fixture
def inspector(servicer: ScriptedServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_the_description_becomes_values_of_the_domain(inspector: GrpcInspector) -> None:
    described = inspector.describe()

    assert described.contract_version == contract.CONTRACT_VERSION_CURRENT
    assert described.definition_path == "/projects/blinky/looper.toml"


def test_the_description_names_the_pro_parts_the_licence_unlocks() -> None:
    licence = contract.LicenseView(
        edition=contract.EDITION_PRO,
        parts=[
            contract.ProPartView(name="architecture", unlocked=False, locked_text="locked"),
            contract.ProPartView(name="scenarios", unlocked=True),
        ],
    )

    described = description_of(contract.Description(license=licence))

    assert (described.edition, described.pro_parts) == ("pro", ("scenarios",))


def test_the_run_state_says_where_the_clock_is_and_how_it_goes(inspector: GrpcInspector) -> None:
    state = inspector.run_state()

    assert (state.now_us, state.clock_mode, state.epoch) == (500_000, ClockMode.PACED, 2)
    assert (state.next_event_seq, state.target_us) == (9, 0)


def test_events_are_asked_for_by_epoch_position_and_kind(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    page = inspector.read_events(epoch=2, from_event_seq=7)

    kinds = [
        contract.EVENT_KIND_SAMPLE,
        contract.EVENT_KIND_PIN,
        contract.EVENT_KIND_EXCHANGE,
        contract.EVENT_KIND_RESET,
        contract.EVENT_KIND_FLASH,
        contract.EVENT_KIND_INTERRUPT,
        contract.EVENT_KIND_PWM,
        contract.EVENT_KIND_GRAPH_SWITCH,
        contract.EVENT_KIND_RTT,
        contract.EVENT_KIND_SWITCHING,
    ]
    assert servicer.asked == [f"events epoch 2 from 7 kinds {kinds}"]
    assert (page.samples[0].value, page.samples[0].sim_us, page.samples[0].event_seq) == (
        2.0,
        500_000,
        7,
    )
    assert (page.next_event_seq, page.sim_now_us, page.epoch_changed) == (10, 500_000, True)


def test_a_range_the_server_could_not_keep_becomes_a_count_of_events(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    servicer.lost = [
        contract.Lost(from_event_seq=3, to_event_seq=5, reason=contract.LOSS_REASON_RING_FULL),
        contract.Lost(
            from_event_seq=10, to_event_seq=10, reason=contract.LOSS_REASON_CLIENT_TOO_SLOW
        ),
    ]

    assert inspector.read_events(2, 0).lost == EventLoss(in_the_ring=3, by_the_client=1)


def test_a_held_clock_is_run_for_a_span_and_the_clear_names_its_epoch(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    inspector.run_for(250_000)
    inspector.clear_recordings(epoch=2)

    assert servicer.asked == ["run for 250000", "clear epoch 2"]


def test_a_run_still_under_way_is_waited_for(
    inspector: GrpcInspector, servicer: ScriptedServicer, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(grpc_inspector, "RUN_POLL_SECONDS", 0.001)
    servicer.runs_still_under_way = 3

    state = inspector.run_for(100_000)

    assert state.target_us == 0
    assert servicer.asked == ["run for 100000", *["observe run"] * 4]


def test_a_pin_is_toggled_by_the_server_and_the_level_it_set_comes_back(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    assert inspector.toggle_pin(3) == "high"
    assert servicer.asked == ["drive pin 3 toggle"]


def test_only_the_adapter_functions_count_as_calls(inspector: GrpcInspector) -> None:
    """The server ranks the profiled firmware functions beside them."""
    assert [one.function for one in inspector.read_timings()] == ["adapter_gpio_write"]


def test_a_refusal_keeps_its_reason(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="build cannot be read"):
        inspector.read_memory()


def test_anything_else_is_a_simulation_that_cannot_be_read(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationUnreachableError, match="closed the channel"):
        inspector.read_buses()


def test_a_change_the_server_declines_is_a_refusal_with_its_text(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    servicer.run_ack = REFUSED_BY_THE_CLOCK

    with pytest.raises(SimulationRefusedError, match="cannot be advanced"):
        inspector.run_for(1_000)


def test_a_refusal_without_a_text_names_the_refusal(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    servicer.reply_ack = contract.Ack(refusal=contract.REFUSAL_UNKNOWN_TARGET)

    with pytest.raises(SimulationRefusedError, match="REFUSAL_UNKNOWN_TARGET"):
        inspector.toggle_pin(3)


@pytest.mark.parametrize("change", ["signal", "message", "watch", "write", "remove", "clear"])
def test_every_change_checks_its_acknowledgement(
    inspector: GrpcInspector, servicer: ScriptedServicer, change: str
) -> None:
    servicer.reply_ack = REFUSED_BY_THE_CLOCK
    changes: dict[str, Callable[[], object]] = {
        "signal": lambda: inspector.apply_signal(10, Signal()),
        "message": lambda: inspector.send_bus_message(BusMessage(2, 0x6FF, b"\x01")),
        "watch": lambda: inspector.watch_variable(7),
        "write": lambda: inspector.write_variable(100, 1.0),
        "remove": lambda: inspector.remove_watch(100),
        "clear": lambda: inspector.clear_recordings(2),
    }

    with pytest.raises(SimulationRefusedError, match="cannot be advanced"):
        changes[change]()


def test_a_signal_is_sent_as_the_contract_carries_it(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    inspector.apply_signal(10, Signal(waveform="sine", amplitude=5.0, frequency_hz=2.0))

    assert servicer.signal is not None
    assert servicer.signal.channel_id == 10
    assert servicer.signal.signal.waveform == "sine"


def test_an_exchange_keeps_what_a_recording_is_read_for(inspector: GrpcInspector) -> None:
    exchange = inspector.read_events(epoch=2, from_event_seq=0).exchanges[0]

    assert exchange.address == 0x123
    assert exchange.display_address == "0x123"
    assert exchange.direction == "inbound"
    assert exchange.payload == b"\x01\x02\x03\x04"
    assert exchange.response == b""
    assert exchange.length == 4
    assert not exchange.accepted
    assert (exchange.sim_us, exchange.event_seq) == (250_000, 9)


def test_an_address_is_formatted_here_in_capital_hexadecimal(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    servicer.exchange.address_value = 0x6FF
    servicer.exchange.response = b"\xff\x00"

    exchange = inspector.read_events(epoch=2, from_event_seq=0).exchanges[0]

    assert exchange.display_address == "0x6FF"
    assert exchange.response == b"\xff\x00"


def test_only_samples_and_exchanges_reach_the_page(inspector: GrpcInspector) -> None:
    """The pin change in the script is another kind of event."""
    page = inspector.read_events(epoch=2, from_event_seq=0)

    assert (len(page.samples), len(page.exchanges)) == (1, 1)


def test_a_bus_message_goes_out_nested_as_the_contract_carries_it(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    inspector.send_bus_message(BusMessage(bus_id=2, address=0x6FF, payload=b"\x01", extended=True))

    assert servicer.bus_request is not None
    message = servicer.bus_request.message
    assert (message.bus_id, message.address, message.payload, message.extended) == (
        2,
        0x6FF,
        b"\x01",
        True,
    )


def test_the_catalogue_becomes_variables(inspector: GrpcInspector) -> None:
    variable = inspector.list_variables()[0]

    assert (variable.variable_id, variable.path, variable.runtime_address) == (
        7,
        "config.gain",
        0x2000,
    )
    assert variable.is_writable
    assert variable.display_type == "uint 1 B"


def test_a_catalogue_that_is_unavailable_is_a_refusal_with_its_reason(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    servicer.catalogue = contract.VariableCatalogue(unavailable_reason="no debug information")

    with pytest.raises(SimulationRefusedError, match="no debug information"):
        inspector.list_variables()


def test_a_catalogue_beyond_the_default_message_size_is_taken(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    """A firmware of ordinary size lists some 45 000 variables, about 12 MB."""
    many = [
        contract.VariableView(variable_id=number, path=f"module_{number}." + "x" * 80)
        for number in range(60_000)
    ]
    servicer.catalogue = contract.VariableCatalogue(variables=many)

    assert servicer.catalogue.ByteSize() > 4 * 1024 * 1024
    assert len(inspector.list_variables()) == 60_000


def test_a_variable_is_watched_written_and_removed(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    watch = inspector.watch_variable(7)
    inspector.write_variable(watch.channel_id, 3.0)
    inspector.remove_watch(watch.channel_id)

    assert servicer.asked == ["watch 7", "remove watch 100"]
    assert servicer.written is not None
    assert (servicer.written.channel_id, servicer.written.value) == (100, 3.0)
    assert watch.range_text == "uint8, 0 to 255"
    assert inspector.read_watches() == (watch,)


def test_a_server_without_this_contract_is_a_mismatch_not_unreachable() -> None:
    """The package carries the version, so an older server knows none of the methods."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    try:
        with pytest.raises(ContractMismatchError, match="does not speak contract version 3"):
            connect(f"127.0.0.1:{port}")
    finally:
        server.stop(None)


def test_an_address_nothing_answers_at_is_unreachable() -> None:
    with pytest.raises(SimulationUnreachableError, match="no inspector server"):
        GrpcInspector("127.0.0.1:9", timeout_seconds=0.2)


def test_a_bus_says_how_many_bytes_one_message_on_it_carries() -> None:
    listed = contract.BusList(
        buses=[contract.BusView(bus_id=2, kind="uart", name="UART1", max_payload_bytes=64)]
    )

    assert buses_of(listed)[0].max_payload_bytes == 64


def test_every_cause_is_sent_for_the_server_to_judge(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    inspector.reset_firmware("brown-out")
    inspector.reset_firmware("software")

    assert servicer.reset_causes == [contract.RESET_CAUSE_BROWN_OUT, contract.RESET_CAUSE_SOFTWARE]


def test_a_word_that_is_no_cause_is_refused_without_a_call(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    with pytest.raises(ValueError, match="not a reset cause: reboot; one of power-on"):
        inspector.reset_firmware("reboot")

    assert servicer.reset_causes == []


def test_the_run_state_says_which_power_cut_is_armed() -> None:
    armed = contract.RunState(power_cut_text="power cut armed: after 4096 bytes of a flash write")

    assert run_status_of(armed).power_cut_text.startswith("power cut armed")
    assert run_status_of(contract.RunState()).power_cut_text == ""


def test_the_run_says_which_boot_it_is() -> None:
    reset = contract.RunState(life=2, resets=1, life_text="RST 1 · watchdog")

    assert run_status_of(reset).life_text == "RST 1 · watchdog"


def test_a_life_a_jump_ended_has_no_cause_and_one_a_power_cut_ended_power_on() -> None:
    jumped = life_of(contract.LifeView(life=1, ended_by=contract.LIFE_END_REASON_JUMP))
    cut = life_of(
        contract.LifeView(
            life=2,
            ended_by=contract.LIFE_END_REASON_POWER_CUT,
            cause=contract.RESET_CAUSE_POWER_ON,
        )
    )

    assert (jumped.cause, jumped.ended_by, jumped.is_running) == ("", "jump", False)
    assert (cut.cause, cut.ended_by) == ("power-on", "power cut")
    assert life_of(contract.LifeView(life=3)).is_running


def test_a_boot_chain_says_what_started_it_in_the_server_s_word() -> None:
    view = contract.BootChainView(
        chains=[contract.BootChain(started_by=contract.RESET_CAUSE_PIN, started_by_text="pin")]
    )

    assert [chain.started_by for chain in chains_of(view)] == ["pin"]


def test_the_clock_is_paced_at_a_multiple_of_real_time(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    inspector.set_pace(10.0)

    assert servicer.asked == ["pace 10.0"]


def test_the_clock_is_told_to_run_at_full_speed(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    inspector.run_at_max()

    assert servicer.asked == ["max speed"]


def test_the_clock_is_held(inspector: GrpcInspector, servicer: ScriptedServicer) -> None:
    inspector.hold()

    assert servicer.asked == ["hold"]


def test_switching_the_mode_does_not_wait_for_a_run(
    inspector: GrpcInspector, servicer: ScriptedServicer
) -> None:
    """Switching the mode returns at once.

    Unlike `run_for`: these name the mode the clock goes to and start no run
    that has an end to reach, so nothing is polled afterwards.
    """
    servicer.runs_still_under_way = 3

    inspector.set_pace(2.0)

    assert servicer.asked == ["pace 2.0"]


def test_a_refused_pace_is_a_refusal(inspector: GrpcInspector, servicer: ScriptedServicer) -> None:
    servicer.run_ack = contract.Ack(refusal=contract.REFUSAL_INVALID, refusal_text="no such pace")

    with pytest.raises(SimulationRefusedError, match="no such pace"):
        inspector.set_pace(10.0)


def test_what_a_paced_clock_slipped_comes_through(inspector: GrpcInspector) -> None:
    """What a paced clock slipped comes through the translation.

    Without these a client can set a pace and never learn whether the
    computer kept up with it.
    """
    state = inspector.run_state()

    assert (state.pace_ratio, state.behind_us, state.slipped_us) == (10.0, 120, 4_000)


def test_the_run_says_why_it_stands_and_nothing_while_it_runs() -> None:
    halted = contract.RunState(
        halt=contract.HaltView(
            kind=contract.HALT_BREAKPOINT,
            text="Breakpoint 2 at app.c:73 (hit 5)",
            short_text="BP 2",
            place=contract.CodePlace(path="src/app.c", line=73),
            at_us=5_000,
        )
    )

    halt = run_status_of(halted).halt

    assert halt is not None
    assert (halt.kind, halt.short_text, halt.place, halt.at_us) == (
        "breakpoint",
        "BP 2",
        ("src/app.c", 73),
        5_000,
    )
    assert run_status_of(contract.RunState()).halt is None
    limited = contract.RunState(
        halt=contract.HaltView(kind=contract.HALT_TIME_LIMIT, text="Ran until 5 s.")
    )
    assert run_status_of(limited).halt == Halt(kind="time_limit", text="Ran until 5 s.")
