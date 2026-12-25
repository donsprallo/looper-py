"""The decoders of the CAN buses over gRPC, mixed into `GrpcInspector` (looper-srv#42)."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.bus_decoder_port import BusDecoderInspector
from looper.application.ports import SimulationRefusedError
from looper.domain.model.bus_decoders import BusDecoder, DecoderRequest
from looper.infrastructure import bus_decoder_translation as translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcBusDecoderCalls(BusDecoderInspector):
    """Listing, adding and removing decoders, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def list_bus_decoders(self) -> tuple[BusDecoder, ...]:
        """Every decoder, those of looper.toml first."""
        listed = self._call(self._stub.ListBusDecoders, contract.ListBusDecodersRequest())
        return tuple(translation.decoder_of(one) for one in listed.decoders)

    def add_bus_decoder(self, request: DecoderRequest) -> BusDecoder:
        """Put a DBC on a bus, in place of another decoder when the request names one."""
        reply = self._call(self._stub.AddBusDecoder, translation.add_request_of(request))
        return _accepted(reply)

    def remove_bus_decoder(self, decoder_id: int) -> BusDecoder:
        """Take a decoder and its channels away."""
        request = contract.RemoveBusDecoderRequest(decoder_id=decoder_id)
        return _accepted(self._call(self._stub.RemoveBusDecoder, request))


def _accepted(reply: contract.BusDecoderReply) -> BusDecoder:
    """The decoder of a reply; a refusal in the server's words when it declined."""
    if not reply.accepted:
        raise SimulationRefusedError(reply.refusal_text)
    return translation.decoder_of(reply.decoder)
