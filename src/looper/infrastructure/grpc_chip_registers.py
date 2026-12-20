"""The registers of a simulation's chips over gRPC, mixed into `GrpcInspector` (stage F).

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusals into the port's.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.chip_register_port import ChipRegisterInspector, HistoryWindow
from looper.domain.model.register_history import RegisterHistory
from looper.infrastructure import register_history_translation as translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcChipRegisterCalls(ChipRegisterInspector):
    """``ReadRegisterHistory`` and ``WriteDeviceRegister``, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def read_register_history(self, window: HistoryWindow) -> RegisterHistory:
        """The accesses in the window, newest first."""
        request = translation.history_request_of(window)
        return translation.history_of(self._call(self._stub.ReadRegisterHistory, request))

    def write_device_register(self, register_id: int, value: int) -> None:
        """Write a chip's register; a value that does not fit is refused in the server's words."""
        request = contract.DeviceRegisterWrite(register_id=register_id, value=value)
        self._taken(self._call(self._stub.WriteDeviceRegister, request))

    def undo_device_register(self, register_id: int) -> None:
        """Restore what the register held before the session's first write of it."""
        request = contract.DeviceRegisterWrite(register_id=register_id, undo=True)
        self._taken(self._call(self._stub.WriteDeviceRegister, request))
