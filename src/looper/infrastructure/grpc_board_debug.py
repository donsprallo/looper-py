"""A board at a debug probe over gRPC, mixed into `GrpcInspector` (looper-srv#17).

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusals into the port's.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.board_debug_port import BoardDebugInspector
from looper.domain.model.target import Target
from looper.infrastructure import target_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

EMPTY = contract.Empty()


class GrpcBoardDebugCalls(BoardDebugInspector):
    """``ObserveTarget``, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def read_target(self) -> Target:
        """The chip and what its core does now."""
        return target_translation.target_of(self._call(self._stub.ObserveTarget, EMPTY))
