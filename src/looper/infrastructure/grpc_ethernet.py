"""Sending a frame over gRPC, mixed into `GrpcInspector` (looper-srv#41)."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.ethernet_port import EthernetInspector
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcEthernetCalls(EthernetInspector):
    """``SendBusMessage`` with a whole frame, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def send_ethernet_frame(self, bus_id: int, raw: bytes) -> None:
        """Put one frame on an Ethernet bus."""
        message = contract.BusMessage(bus_id=bus_id, ethernet_frame=raw)
        request = contract.BusMessageRequest(message=message)
        self._taken(self._call(self._stub.SendBusMessage, request).ack)
