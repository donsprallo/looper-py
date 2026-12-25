"""A DBC on a CAN bus, whose signals the server gives as channels (looper-srv#42).

`Simulation.read_dbc` only reads a file; a decoder puts it on a bus, and every
signal of it is a channel from then on, with one sample behind each frame.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class DecoderState(StrEnum):
    """How a decoder is doing; `BusDecoder.text` says it in the server's words."""

    #: A server from before the states.
    UNKNOWN = "unknown"
    DECODES = "decodes"
    #: A restart could not make it again. It has no channels; the next restart tries it anew.
    FAILED = "failed"
    #: It decodes with the file as it was read; the one on the disk is another by now, or gone.
    FILE_CHANGED = "file_changed"


@dataclass(frozen=True)
class BusSignal:
    """The signal of a DBC a channel is, and the frame it comes from.

    Attributes:
        decoder_id: The decoder that gives the channel.
        bus_id: The bus its frames cross.
        message_name: The message, as the DBC calls it.
        signal_name: The signal, as the DBC calls it.
        address: The message's CAN identifier.
        extended: Whether that is a 29 bit identifier.
        minimum: The least value the DBC allows, if it says.
        maximum: The greatest, if it says.
        multiplex_text: ``only while Mode is 1``; empty for a signal every
            frame carries.
        decimals: The digits after the point its values have; None when the
            DBC's factor and offset do not say.
    """

    decoder_id: int
    bus_id: int
    message_name: str
    signal_name: str
    address: int
    extended: bool = False
    minimum: float | None = None
    maximum: float | None = None
    multiplex_text: str = ""
    decimals: int | None = None


@dataclass(frozen=True)
class DecoderRequest:
    """A DBC to put on a bus.

    Attributes:
        bus_id: The CAN bus.
        path: The file, on the server's disk.
        prefix: Goes in front of every channel's name, with a dot; empty for none.
        messages: Only these messages; empty for every one.
        direction: ``outbound`` for the frames the firmware sends,
            ``inbound`` for those that reach it, None for both.
        replaces_decoder_id: The decoder it takes the place of; 0 for none.

    Raises:
        ValueError: If the direction is none of the three.
    """

    bus_id: int
    path: str
    prefix: str = ""
    messages: tuple[str, ...] = ()
    direction: str | None = "outbound"
    replaces_decoder_id: int = 0

    def __post_init__(self) -> None:
        """Refuse a direction there is not."""
        if self.direction not in ("outbound", "inbound", None):
            raise ValueError(f"{self.direction!r} is no direction; 'outbound', 'inbound' or None")


@dataclass(frozen=True)
class BusDecoder:
    """A DBC on a bus, and what became of it.

    Attributes:
        decoder_id: Its number. A restart gives every decoder a new one.
        bus_id: The bus; 0 when looper.toml names one there is not.
        path: Where the server read the file.
        text: ``12 messages, 48 signals``, or why a restart could not make it again.
        state: How it is doing.
        channel_ids: The channels its signals are.
        direction: Which frames it reads: ``outbound``, ``inbound``, or None for both.
        prefix: What stands in front of its channels' names; empty for nothing.
        messages: The messages it was asked for; empty for every one.
        from_definition: Whether looper.toml has it, in ``[[can.decode]]``;
            only such a one cannot be replaced.
        decoded_frames: The frames whose signals were read since the recording began.
        unknown_frames: The frames whose identifier the DBC does not have.
        short_frames: The decoded frames with fewer bytes than the DBC says.
    """

    decoder_id: int
    bus_id: int
    path: str
    text: str = ""
    state: DecoderState = DecoderState.DECODES
    channel_ids: tuple[int, ...] = ()
    direction: str | None = "outbound"
    prefix: str = ""
    messages: tuple[str, ...] = ()
    from_definition: bool = False
    decoded_frames: int = 0
    unknown_frames: int = 0
    short_frames: int = 0
