"""The signals of a DBC as channels, from a test (looper-srv#42).

A mixin of `Simulation`, so that both files stay readable. The server
decodes; a test then reads the signals as it reads every other channel.
"""

from __future__ import annotations

import os
from collections.abc import Iterable

from looper.application.bus_naming import bus_id_named
from looper.application.ports import Inspector
from looper.domain.model.bus_decoders import BusDecoder, DecoderRequest


class BusDecoding:
    """The decoders of the CAN buses: list, add, replace, remove."""

    _inspector: Inspector

    def bus_decoders(self) -> tuple[BusDecoder, ...]:
        """Every DBC on a bus, those of looper.toml first, with what each read so far."""
        return self._inspector.list_bus_decoders()

    def add_bus_decoder(
        self,
        bus: str,
        path: str | os.PathLike[str],
        *,
        prefix: str = "",
        messages: Iterable[str] = (),
        direction: str | None = "outbound",
        replaces: BusDecoder | None = None,
    ) -> BusDecoder:
        """Decode a CAN bus with a DBC: each signal is a channel from now on.

        ``simulation.channel("Status.Voltage").value`` is then the signal
        Voltage of the message Status, and ``check.channel(...)`` expects
        things of it. Frames that were recorded before are decoded as well.
        The decoder stays over a restart, which reads the file anew, and
        every client of the simulation sees its channels.

        Args:
            bus: The CAN bus, as the firmware calls it.
            path: The DBC, on the server's disk; a relative path counts from
                the folder the server was started in.
            prefix: Goes in front of the channels' names, with a dot; needed
                where a name is there already.
            messages: Only these messages of the file; empty for every one.
            direction: ``"outbound"`` for the frames the firmware sends,
                ``"inbound"`` for those that reach it, None for both.
            replaces: A decoder this one takes the place of, in one step.
                With the same file it reads one that has changed. When the
                new one is refused, the old one goes on. Its channels are
                new ones, with new numbers.

        Raises:
            ValueError: If the direction is none of the three.
            SimulationRefusedError: If the bus is no CAN bus, the file cannot
                be read or a channel's name is taken; the message says which.
        """
        request = DecoderRequest(
            bus_id=bus_id_named(self._inspector, bus),
            path=os.fspath(path),
            prefix=prefix,
            messages=tuple(messages),
            direction=direction,
            replaces_decoder_id=replaces.decoder_id if replaces is not None else 0,
        )
        return self._inspector.add_bus_decoder(request)

    def remove_bus_decoder(self, decoder: BusDecoder) -> None:
        """Take a decoder and its channels away; one of looper.toml is back at the next start.

        Raises:
            SimulationRefusedError: If the decoder is not there any more.
        """
        self._inspector.remove_bus_decoder(decoder.decoder_id)
