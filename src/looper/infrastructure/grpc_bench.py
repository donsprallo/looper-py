"""The bench calls over gRPC, mixed into `GrpcInspector`.

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusal into `SimulationRefusedError` and the
free download's `PERMISSION_DENIED` into `ProFeatureLockedError`, each with
the server's sentence.
"""

from __future__ import annotations

from collections.abc import Callable
from functools import partial
from typing import Any

from looper.application.bench_port import BenchInspector
from looper.domain.model.bench import BenchMode, BenchState, JoinCandidates, JoinKind, JoinPorts
from looper.domain.model.bench_board import BenchBoard
from looper.infrastructure import bench_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

EMPTY = contract.Empty()
#: How long a look at the bench may take. The servers of a bench tell each other
#: what changed through files; a look that does not come back in this time is a
#: server that no longer answers, not a slow one.
READ_TIMEOUT_SECONDS = 10.0


class GrpcBenchCalls(BenchInspector):
    """The calls of the group ``bench`` over the stub, the Bench page's among them."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def read_bench(self) -> BenchState:
        """The bench as the server sees it."""
        observe = partial(self._stub.ObserveBench, timeout=READ_TIMEOUT_SECONDS)
        return bench_translation.bench_state_of(self._call(observe, EMPTY))

    def read_join_candidates(self, bus_id: int, ports: JoinPorts) -> JoinCandidates:
        """The other servers on this PC, joinable or not."""
        request = contract.JoinCandidatesRequest(
            bus_id=bus_id,
            kind=_kind_of(ports.kind),
            uart_port=ports.uart_port,
            pin_id=ports.pin_id,
            delay_us=ports.delay_us,
        )
        describe = partial(self._stub.DescribeJoinCandidates, timeout=READ_TIMEOUT_SECONDS)
        listing = self._call(describe, request)
        return bench_translation.join_candidates_of(listing)

    def join_bus(
        self, bus_id: int, peer_instance_id: str, peer_bus_id: int, ports: JoinPorts
    ) -> BenchState:
        """Ask for the join; the server answers before both restart."""
        request = contract.JoinRequest(
            bus_id=bus_id,
            peer_instance_id=peer_instance_id,
            peer_bus_id=peer_bus_id,
            kind=_kind_of(ports.kind),
            uart_port=ports.uart_port,
            peer_uart_port=ports.peer_uart_port,
            pin_id=ports.pin_id,
            peer_pin_id=ports.peer_pin_id,
            delay_us=ports.delay_us,
        )
        return bench_translation.bench_state_of(self._call(self._stub.JoinBus, request))

    def leave_bench(self) -> BenchState:
        """Ask to leave; the server answers before the devices restart alone."""
        return bench_translation.bench_state_of(self._call(self._stub.LeaveBench, EMPTY))

    def read_bench_board(self) -> BenchBoard:
        """The Bench page as the server answers it."""
        observe = partial(self._stub.ObserveBenchBoard, timeout=READ_TIMEOUT_SECONDS)
        return bench_translation.bench_board_of(self._call(observe, EMPTY))

    def change_bench_mode(self, mode: BenchMode, quantum_us: int = 0) -> BenchState:
        """Ask the bench to run so; a change without a join is the mode's."""
        wire_mode = (
            contract.BENCH_MODE_LOOSE if mode is BenchMode.LOOSE else contract.BENCH_MODE_EXACT
        )
        request = contract.BenchChange(mode=wire_mode, loose_quantum_us=quantum_us)
        return bench_translation.bench_state_of(self._call(self._stub.ChangeBench, request))

    def change_bench(self, join: str, *, delay_us: int = 0, remove: bool = False) -> BenchState:
        """Ask the bench for the change; the server answers with the bench as it stands."""
        request = contract.BenchChange(join=join, delay_us=delay_us, remove=remove)
        return bench_translation.bench_state_of(self._call(self._stub.ChangeBench, request))


def _kind_of(kind: JoinKind) -> str:
    """`JoinKind.UART` as ``JOIN_KIND_UART``, the name protobuf takes for the enum's value."""
    return f"JOIN_KIND_{kind.name}"
