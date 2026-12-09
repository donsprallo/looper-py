"""The Bench page through the gRPC adapter and the translation (bench stage 2, L2-5)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import SimulationRefusedError
from looper.domain.model.bench import BenchMode, JoinKind
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

SHORT = "The wire HEAT_IGN cannot have a delay of 1 µs. A wire needs a delay of 2 µs or more."


class BoardServicer(service.InspectorServicer):  # type: ignore[misc]
    """Answers a bench of two with a UART rail and a wire; refuses a delay under 2 µs."""

    def __init__(self) -> None:
        self.changes: list[Any] = []

    def ObserveBenchBoard(self, request: Any, context: Any) -> contract.BenchBoardView:
        port = contract.BenchCardPort(
            key="pin:IGN", label="IGN", is_input=True, level_text="high", joined=True
        )
        card = contract.BenchCard(device="gateway", index=1, where_text="this PC", ports=[port])
        tap = contract.BenchTap(device="gateway", port_key="bus:UART1", text="312 B")
        rail = contract.BenchRail(
            join="CONSOLE", kind=contract.JOIN_KIND_UART, title="CONSOLE", taps=[tap]
        )
        wire = contract.BenchPinWire(join="HEAT_IGN", delay_us=50, delay_text="+50 µs")
        return contract.BenchBoardView(
            revision=7, title="BENCH", cards=[card], rails=[rail], wires=[wire]
        )

    def ChangeBench(self, request: Any, context: Any) -> contract.BenchState:
        self.changes.append(request)
        if not request.join:
            return contract.BenchState(
                revision=4,
                mode=request.mode,
                quantum_us=request.loose_quantum_us,
                mode_text="loose · every 1 ms · frames and edges up to 1 ms late",
                buses=[
                    contract.JoinedBus(
                        label="CAN1",
                        late_frames=84,
                        late_text="84 frames late",
                        host_text="⇱ socketcand :29536 via thermostat · 1 client",
                    )
                ],
            )
        if not request.remove and request.delay_us < 2:
            context.abort(grpc.StatusCode.FAILED_PRECONDITION, SHORT)
        return contract.BenchState(revision=3, phase=contract.BENCH_PHASE_ON_BENCH)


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


def test_the_page_carries_cards_rails_and_wires(inspector: GrpcInspector) -> None:
    board = inspector.read_bench_board()

    ign = board.card("gateway").ports[0]
    assert (board.revision, ign.key, ign.is_input, ign.level_text) == (7, "pin:IGN", True, "high")
    console = board.rail("CONSOLE")
    assert (console.kind, console.taps[0].text) == (JoinKind.UART, "312 B")
    assert board.wires[0].delay_text == "+50 µs"


def test_a_change_is_asked_and_a_refusal_carries_the_server_s_sentence(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    inspector.change_bench("HEAT_IGN", delay_us=80)
    inspector.change_bench("CONSOLE", remove=True)
    with pytest.raises(SimulationRefusedError, match="2 µs or more"):
        inspector.change_bench("HEAT_IGN", delay_us=1)

    asked = [(change.join, change.delay_us, change.remove) for change in servicer.changes]
    assert asked == [("HEAT_IGN", 80, False), ("CONSOLE", 0, True), ("HEAT_IGN", 1, False)]


def test_a_mode_is_a_change_without_a_join(
    inspector: GrpcInspector, servicer: BoardServicer
) -> None:
    state = inspector.change_bench_mode(BenchMode.LOOSE, 1000)

    asked = servicer.changes[0]
    assert (asked.join, asked.mode, asked.loose_quantum_us) == ("", contract.BENCH_MODE_LOOSE, 1000)
    assert (state.mode, state.quantum_us, state.buses[0].late_frames) == (BenchMode.LOOSE, 1000, 84)
    assert state.mode_text.startswith("loose")
    assert state.buses[0].host_text == "⇱ socketcand :29536 via thermostat · 1 client"
