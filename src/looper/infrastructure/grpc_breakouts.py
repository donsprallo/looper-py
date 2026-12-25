"""The breakout calls over gRPC, mixed into `GrpcInspector`.

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusal into `SimulationRefusedError` and the
free download's `PERMISSION_DENIED` into `ProFeatureLockedError`, each with
the server's sentence. A change the server declines is an `Ack` with a
refusal, which `_taken` turns into the same error.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.breakout_port import BreakoutInspector
from looper.domain.model.breakouts import (
    Breakout,
    BreakoutKinds,
    BreakoutProtocol,
    BreakoutRequest,
    Breakouts,
)
from looper.infrastructure import breakout_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

EMPTY = contract.Empty()


class GrpcBreakoutCalls(BreakoutInspector):
    """`DescribeBreakoutKinds`, `ObserveBreakouts`, `Open`/`Change`/`CloseBreakout`."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def read_breakout_kinds(self, bus_id: int, uart_port: int) -> BreakoutKinds:
        """What the server offers for one bus."""
        request = contract.BreakoutKindsRequest(bus_id=bus_id, uart_port=uart_port)
        kinds = self._call(self._stub.DescribeBreakoutKinds, request)
        return breakout_translation.breakout_kinds_of(kinds)

    def read_breakouts(self) -> Breakouts:
        """Every breakout the server lists."""
        state = self._call(self._stub.ObserveBreakouts, EMPTY)
        return breakout_translation.breakouts_of(state)

    def open_breakout(self, request: BreakoutRequest) -> Breakout:
        """Ask the server to open one."""
        return self._made(self._call(self._stub.OpenBreakout, _request_of(request)))

    def change_breakout(self, request: BreakoutRequest) -> Breakout:
        """Ask the server to open one again with other settings."""
        return self._made(self._call(self._stub.ChangeBreakout, _request_of(request)))

    def close_breakout(self, breakout_id: int) -> str:
        """Ask the server to close one."""
        request = contract.CloseBreakoutRequest(breakout_id=breakout_id)
        reply = self._call(self._stub.CloseBreakout, request)
        self._taken(reply.ack)
        return str(reply.notice_text)

    def _made(self, reply: contract.BreakoutReply) -> Breakout:
        """The breakout of a reply the server took, with its notice."""
        self._taken(reply.ack)
        return breakout_translation.breakout_of(reply.breakout, reply.notice_text)


def _request_of(request: BreakoutRequest) -> contract.BreakoutRequest:
    return contract.BreakoutRequest(
        breakout_id=request.breakout_id,
        bus_id=request.bus_id,
        uart_port=request.uart_port,
        kind=breakout_translation.kind_value(request.kind),
        port=request.port,
        number=request.number,
        link=request.link,
        overflow=breakout_translation.overflow_value(request.overflow),
        protocol=(
            contract.BREAKOUT_PROTOCOL_SLCAN
            if request.protocol is BreakoutProtocol.SLCAN
            else contract.BREAKOUT_PROTOCOL_RAW
        ),
        peer=request.peer,
    )
