"""A simulation's displays over gRPC, mixed into `GrpcInspector` (looper-srv#94).

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusals into the port's.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.display_port import DisplayInspector
from looper.domain.model.displays import DisplayEntry, DisplayFrame
from looper.infrastructure import display_translation as translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcDisplayCalls(DisplayInspector):
    """``ObserveDisplays`` and ``ReadDisplay``, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def observe_displays(self) -> tuple[DisplayEntry, ...]:
        """Every display of the simulation."""
        return translation.entries_of(self._call(self._stub.ObserveDisplays, contract.Empty()))

    def read_display(self, name: str) -> DisplayFrame:
        """One display's picture now."""
        request = contract.DisplayChoice(name=name)
        return translation.frame_of(self._call(self._stub.ReadDisplay, request))
