"""Switch networks over gRPC, mixed into `GrpcInspector` (circuit simulation, stage D).

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusals into the port's.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.switching_port import SwitchingInspector
from looper.domain.model.switching import SwitchingFault, SwitchingPath, SwitchingState
from looper.infrastructure import switching_translation as translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

EMPTY = contract.Empty()


class GrpcSwitchingCalls(SwitchingInspector):
    """``DescribeSwitching`` and the rest of the group, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def describe_switching(self) -> SwitchingState:
        """The networks of looper.toml."""
        return translation.state_of(self._call(self._stub.DescribeSwitching, EMPTY))

    def observe_switching(self) -> SwitchingState:
        """The networks with their state now."""
        return translation.state_of(self._call(self._stub.ObserveSwitching, EMPTY))

    def query_switching_path(self, network: str, from_net: str, to_net: str) -> SwitchingPath:
        """Whether two nets are connected now."""
        request = contract.SwitchingPathRequest(network=network, from_net=from_net, to_net=to_net)
        return translation.path_of(self._call(self._stub.QuerySwitchingPath, request))

    def set_switching_fault(self, fault: SwitchingFault) -> None:
        """Set or clear a fault; one the server declines is refused in its words."""
        request = translation.fault_request_of(fault)
        self._taken(self._call(self._stub.SetSwitchingFault, request))
