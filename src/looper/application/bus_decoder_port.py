"""What the port answers about the decoders of a simulation's buses (looper-srv#42).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. A decoder is the server's, so every client sees its channels.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.bus_decoders import BusDecoder, DecoderRequest


class BusDecoderInspector(ABC):
    """``ListBusDecoders``, ``AddBusDecoder`` and ``RemoveBusDecoder``."""

    @abstractmethod
    def list_bus_decoders(self) -> tuple[BusDecoder, ...]:
        """Every decoder, those of looper.toml first."""

    @abstractmethod
    def add_bus_decoder(self, request: DecoderRequest) -> BusDecoder:
        """Put a DBC on a bus, in place of another decoder when the request names one.

        Raises:
            SimulationRefusedError: If the bus is no CAN bus, the file cannot
                be read or a name is taken; a decoder to replace then stays.
        """

    @abstractmethod
    def remove_bus_decoder(self, decoder_id: int) -> BusDecoder:
        """Take a decoder and its channels away.

        Raises:
            SimulationRefusedError: If there is no such decoder, or it cannot
                be taken away.
        """
