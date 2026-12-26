"""Faults at the inputs over gRPC, mixed into `GrpcInspector` as its other groups are."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.input_fault_port import InputFaultInspector
from looper.domain.model.input_faults import InputFault
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcInputFaultCalls(InputFaultInspector):
    """``SetInputFault``, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def set_input_fault(self, fault: InputFault) -> None:
        """Set or clear a fault; one the server declines is refused in its words."""
        self._taken(self._call(self._stub.SetInputFault, _request_of(fault)))


def _request_of(fault: InputFault) -> contract.InputFaultRequest:
    """The message of a fault; a value nobody gave stays out, since 0 is one."""
    return contract.InputFaultRequest(
        pin_id=fault.pin_id,
        channel_id=fault.channel_id,
        kind=contract.InputFaultKind.Value(f"INPUT_FAULT_{fault.kind.value}"),
        value=fault.value,
        until_restart=fault.until_restart,
    )
