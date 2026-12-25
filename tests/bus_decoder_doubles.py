"""The scripted inspector's bus decoders (looper-srv#42)."""

from __future__ import annotations

from looper.application.ports import SimulationRefusedError
from looper.domain.model.bus_decoders import BusDecoder, DecoderRequest


class ScriptedBusDecoders:
    """Keeps the decoders a test adds, numbered as they come."""

    def __init__(self) -> None:
        self.decoders: dict[int, BusDecoder] = {}
        self.decoder_requests: list[DecoderRequest] = []

    def list_bus_decoders(self) -> tuple[BusDecoder, ...]:
        return tuple(self.decoders.values())

    def add_bus_decoder(self, request: DecoderRequest) -> BusDecoder:
        self.decoder_requests.append(request)
        self.decoders.pop(request.replaces_decoder_id, None)
        decoder = BusDecoder(len(self.decoder_requests), request.bus_id, request.path)
        self.decoders[decoder.decoder_id] = decoder
        return decoder

    def remove_bus_decoder(self, decoder_id: int) -> BusDecoder:
        if decoder_id not in self.decoders:
            raise SimulationRefusedError(f"there is no decoder {decoder_id}")
        return self.decoders.pop(decoder_id)
