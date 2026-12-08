"""A board at a probe through the gRPC adapter: core, fault, registers, RTT (looper-srv#17)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import ProFeatureLockedError, SimulationRefusedError
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

HALTED = contract.TargetView(
    chip="STM32L152RETx",
    probe_text="ST-Link V2-1 (0483:3752, 066BFF54)",
    core_state=contract.CORE_STATE_HALTED,
    pc_text="0x080000c4 main.c:57",
    halt_reason_text="halted by request at main.c:57",
    halted_at=contract.CodePlace(path="src/main.c", line=57),
)


class BoardServicer(service.InspectorServicer):  # type: ignore[misc]
    """A board at a probe, or a server that refuses with a status and a sentence."""

    def __init__(self) -> None:
        self.target = HALTED
        self.refusal: tuple[grpc.StatusCode, str] | None = None
        self.register_reads: list[Any] = []
        self.rtt_writes: list[Any] = []
        self.event_filters: list[Any] = []

    def ObserveTarget(self, request: Any, context: Any) -> contract.TargetView:
        if self.refusal is not None:
            context.abort(*self.refusal)
        return self.target

    def DescribeRegisters(self, request: Any, context: Any) -> contract.RegisterMap:
        idr = contract.RegisterView(
            register_id=7,
            name="IDR",
            address=0x4002_0010,
            size_bits=32,
            access_text="read-only",
            fields=[contract.FieldView(name="IDR5", bit_offset=5, bit_width=1)],
        )
        gpioa = contract.PeripheralView(name="GPIOA", base_address=0x4002_0000, registers=[idr])
        return contract.RegisterMap(source_text="test.svd", peripherals=[gpioa])

    def ObserveRtt(self, request: Any, context: Any) -> contract.RttView:
        up = contract.RttChannelView(
            channel=0,
            direction=contract.RTT_UP,
            bytes=14,
            short_text="RTT 0",
            no_down_text="RTT 0 has no down channel; the firmware reads nothing from here.",
        )
        down = contract.RttChannelView(channel=0, direction=contract.RTT_DOWN, size=16)
        return contract.RttView(text="RTT control block", found=True, channels=[up, down])

    def WriteRtt(self, request: Any, context: Any) -> contract.Ack:
        self.rtt_writes.append(request)
        if request.channel != 0:
            text = f"RTT channel {request.channel} is not a down channel."
            return contract.Ack(refusal=contract.REFUSAL_UNKNOWN_TARGET, refusal_text=text)
        return contract.Ack()

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        self.event_filters.append(request.filter)
        up = contract.RttEvent(channel=0, direction=contract.RTT_UP, data=b"tick 1\n")
        down = contract.RttEvent(channel=0, direction=contract.RTT_DOWN, data=b"hi\n")
        events = [
            contract.Event(event_seq=4, sim_us=100, rtt=up),
            contract.Event(event_seq=5, sim_us=120, rtt=down),
        ]
        return contract.EventBatch(events=events, next_event_seq=6)

    def ReadRegisters(self, request: Any, context: Any) -> contract.RegisterValues:
        self.register_reads.append(request)
        field = contract.FieldValue(name="IDR5", value=1, value_text="1 · high")
        value = contract.RegisterValue(
            register_id=7, raw=0x20, display_value="0x0000_0020", fields=[field], read=True
        )
        return contract.RegisterValues(values=[value], note="read while the core runs")


@pytest.fixture
def servicer() -> BoardServicer:
    return BoardServicer()


@pytest.fixture
def inspector(servicer: BoardServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_halted_core_comes_with_its_line_and_its_state_by_name(inspector: GrpcInspector) -> None:
    target = inspector.read_target()

    assert (target.chip, target.core_state) == ("STM32L152RETx", "halted")
    assert (target.pc_text, target.halted_at) == ("0x080000c4 main.c:57", ("src/main.c", 57))
    assert target.probe_text.startswith("ST-Link")


def test_a_board_that_is_gone_says_why_and_stands_at_no_line(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    servicer.target = contract.TargetView(
        core_state=contract.CORE_STATE_DETACHED, problem_text="No probe is connected."
    )

    target = inspector.read_target()

    assert (target.core_state, target.problem_text) == ("detached", "No probe is connected.")
    assert target.halted_at is None


def test_a_simulation_s_refusal_is_a_refusal(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    sentence = "ObserveTarget answers on a board at a probe."
    servicer.refusal = (grpc.StatusCode.FAILED_PRECONDITION, sentence)

    with pytest.raises(SimulationRefusedError, match=sentence):
        inspector.read_target()


def test_a_board_without_a_licence_is_locked(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    servicer.refusal = (grpc.StatusCode.PERMISSION_DENIED, "Hardware is part of looper Pro.")

    with pytest.raises(ProFeatureLockedError, match="looper Pro"):
        inspector.read_target()


def test_a_fault_comes_decoded_with_its_bits_its_line_and_its_address(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    servicer.target = contract.TargetView(
        chip="STM32L152RETx",
        core_state=contract.CORE_STATE_HALTED,
        fault=contract.FaultView(
            kind=contract.FAULT_KIND_HARD,
            title_text="HardFault, escalated from a BusFault: precise data bus error",
            short_text="HardFault · PRECISERR",
            bits=[
                contract.FaultBit(register="HFSR", name="FORCED", text="Escalated."),
                contract.FaultBit(register="CFSR.BFSR", name="PRECISERR", text="Precise."),
            ],
            stacked_at=contract.CodePlace(path="src/main.c", line=88),
            stacked_pc_text="0x08000412 main.c:88 (stacked PC)",
            fault_address=0x2000_5040,
            fault_address_text="0x20005040 · app.buffer + 64 (just past its end)",
            advice_text="Look at the index.",
        ),
    )

    fault = inspector.read_target().fault

    assert fault is not None
    assert (fault.kind, fault.short) == ("hard", "HardFault · PRECISERR")
    assert [(one.register, one.name) for one in fault.bits] == [
        ("HFSR", "FORCED"),
        ("CFSR.BFSR", "PRECISERR"),
    ]
    assert fault.stacked_place == ("src/main.c", 88)
    assert (fault.fault_address, fault.advice) == (0x2000_5040, "Look at the index.")


def test_a_lockup_is_named_by_its_kind(inspector: GrpcInspector, servicer: BoardServicer) -> None:
    servicer.target = contract.TargetView(
        core_state=contract.CORE_STATE_LOCKED_UP,
        fault=contract.FaultView(kind=contract.FAULT_KIND_LOCKUP, title_text="Locked up."),
    )

    fault = inspector.read_target().fault

    assert fault is not None
    assert (fault.kind, fault.title, fault.stacked_place) == ("lockup", "Locked up.", None)


def test_a_running_board_has_no_fault(inspector: GrpcInspector, servicer: BoardServicer) -> None:
    servicer.target = contract.TargetView(core_state=contract.CORE_STATE_RUNNING)

    assert inspector.read_target().fault is None


def test_the_register_map_comes_with_its_peripherals_registers_and_fields(
    inspector: GrpcInspector,
) -> None:
    register_map = inspector.describe_registers()

    (gpioa,) = register_map.peripherals
    idr = register_map.register("GPIOA.IDR")
    assert (register_map.source_text, gpioa.base_address) == ("test.svd", 0x4002_0000)
    assert (idr.register_id, idr.access_text, idr.fields[0].name) == (7, "read-only", "IDR5")


def test_registers_are_read_by_number_with_side_effects_only_when_asked(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    (value,) = inspector.read_registers([7], with_side_effects=True)

    (asked,) = servicer.register_reads
    assert (list(asked.register_ids), asked.with_side_effects) == ([7], True)
    assert (value.raw, value.display_value, value.read) == (0x20, "0x0000_0020", True)
    assert (value.field("IDR5").value_text, value.note) == ("1 · high", "read while the core runs")


def test_the_rtt_block_comes_with_its_channels_by_direction(inspector: GrpcInspector) -> None:
    block = inspector.read_rtt()

    assert (block.text, block.found) == ("RTT control block", True)
    assert [(one.direction, one.moved_bytes) for one in block.channels] == [("up", 14), ("down", 0)]
    assert block.channels[0].short_text == "RTT 0"
    assert block.channels[0].no_down_text.startswith("RTT 0 has no down channel")


def test_rtt_bytes_are_written_and_a_refusal_carries_the_server_s_sentence(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    inspector.write_rtt(0, b"hello\n")

    with pytest.raises(SimulationRefusedError, match="RTT channel 2 is not a down channel."):
        inspector.write_rtt(2, b"x")
    assert (servicer.rtt_writes[0].channel, servicer.rtt_writes[0].data) == (0, b"hello\n")


def test_rtt_events_are_asked_for_and_come_with_their_direction(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    page = inspector.read_events(epoch=0, from_event_seq=0)

    assert contract.EVENT_KIND_RTT in servicer.event_filters[0].kinds
    assert [(one.event_seq, one.direction, one.data) for one in page.rtt] == [
        (4, "up", b"tick 1\n"),
        (5, "down", b"hi\n"),
    ]
    assert page.rtt[0].at_us == 100
