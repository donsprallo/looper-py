"""RTT on a board: the firmware's channels to and from the host (board debugging BD5).

SEGGER RTT is a control block in the firmware's RAM with ring buffers the
probe reads and writes while the core runs: up channels carry the
firmware's ``printf`` output to the host, down channels carry input to it.
The server finds the block and puts every byte that moves into the event
stream; what the bytes mean is the firmware's.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RttBytes:
    """Bytes that moved on an RTT channel, as one event of the stream.

    Attributes:
        event_seq: The event's number in the stream.
        channel: The channel's number.
        direction: ``up`` (firmware to host) or ``down`` (host to firmware).
        data: The bytes, as they moved.
        at_us: When, in the target's time.
    """

    event_seq: int
    channel: int
    direction: str
    data: bytes
    at_us: int = 0


@dataclass(frozen=True)
class RttChannelInfo:
    """One channel of the control block.

    Attributes:
        channel: Its number.
        direction: ``up`` or ``down``.
        name: The firmware's name for it, ``Terminal``.
        size: Its ring buffer's size in bytes.
        mode_text: ``skips when full`` or ``blocks when full``.
        moved_bytes: The bytes it carried since the server attached.
        text: ``RTT 0 · Terminal · 1.2 kB``.
        short_text: Its name without the byte count, ``RTT 0 · Terminal``.
        no_down_text: On an up channel without a down channel of its number,
            why nothing can be written to it: ``RTT 1 has no down channel; the
            firmware reads nothing from here.`` Empty otherwise.
    """

    channel: int
    direction: str
    name: str = ""
    size: int = 0
    mode_text: str = ""
    moved_bytes: int = 0
    text: str = ""
    short_text: str = ""
    no_down_text: str = ""


@dataclass(frozen=True)
class RttBlock:
    """The firmware's RTT control block, or why there is none.

    Attributes:
        text: ``RTT control block at 0x20000018 (_SEGGER_RTT): 1 up, 1 down
            channels``, ``Looking for an RTT control block in RAM…``, or why
            there is none: ``blinky.elf has no _SEGGER_RTT and none was found
            in RAM.``
        found: Whether the block was found.
        channels: Its channels, up and down.
    """

    text: str
    found: bool = False
    channels: tuple[RttChannelInfo, ...] = ()
