"""TECMP: what a capture module logs, in frames of EtherType 0x99FE.

A message is a head of 12 bytes and, where it logs or replays, one entry after
the other, each a head of 16 bytes and its data. Every number is big endian::

    from looper.decoding import tecmp

    for frame in simulation.ethernet.frames(ethertype=tecmp.ETHERTYPE):
        for entry in tecmp.decode(frame.payload):
            print(entry.channel_id, entry.timestamp_ns, entry.data)

Not read here, because no description at hand settles it: the content of the
status, control and event messages, the content of an entry other than CAN data
(CAN FD, LIN, FlexRay, Ethernet, analog …), what the single data flags mean,
and putting an entry back together that was split over several messages. The
bytes and the flags are handed out as they are.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import Final

#: The EtherType of TECMP.
ETHERTYPE: Final = 0x99FE

#: The message types whose payload is a list of entries.
LOGGING_STREAM: Final = 0x03
REPLAY_DATA: Final = 0x0A

#: The data type of an entry that `can_data` reads.
CAN_DATA: Final = 0x0002

_HEAD = struct.Struct(">HHBBHHH")
_ENTRY_HEAD = struct.Struct(">IQHH")
_CAN_HEAD = struct.Struct(">IB")
_NANOSECONDS = (1 << 62) - 1
_EXTENDED = 1 << 31
_IDENTIFIER = (1 << 29) - 1


@dataclass(frozen=True)
class Head:
    """The first 12 bytes of a message: who sent it and what it holds."""

    device_id: int
    counter: int
    version: int
    message_type: int
    data_type: int
    device_flags: int

    @property
    def lists_entries(self) -> bool:
        """Whether `decode` can read the message."""
        return self.message_type in (LOGGING_STREAM, REPLAY_DATA)


@dataclass(frozen=True)
class Entry:
    """One logged item of a message.

    `timestamp_flags` are the two bits above the 62 of the timestamp. A clock
    that is not synchronized is marked there.
    """

    channel_id: int
    timestamp_ns: int
    timestamp_flags: int
    data_type: int
    data_flags: int
    data: bytes


@dataclass(frozen=True)
class CanData:
    """The CAN message in an entry of the data type `CAN_DATA`."""

    identifier: int
    extended: bool
    data: bytes


def head(payload: bytes) -> Head:
    """Read the head of a message, of any type.

    Args:
        payload: What follows the EtherType in the frame.

    Raises:
        ValueError: If there are fewer than 12 bytes.
    """
    if len(payload) < _HEAD.size:
        raise ValueError(
            f"a TECMP message starts with a head of {_HEAD.size} bytes, these are {len(payload)}"
        )
    device, counter, version, message_type, data_type, _reserved, flags = _HEAD.unpack_from(payload)
    return Head(device, counter, version, message_type, data_type, flags)


def decode(payload: bytes) -> tuple[Entry, ...]:
    """Read the entries of a logging or replay message, in their order.

    Zeros behind the last entry are the filling of a short Ethernet frame. An
    entry that is itself nothing but zeros therefore cannot be told from it.

    Args:
        payload: What follows the EtherType in the frame.

    Raises:
        ValueError: If a length does not fit the bytes, or the message is of a
            type that lists no entries. `head` tells the types apart before.
    """
    message = head(payload)
    if not message.lists_entries:
        raise ValueError(
            f"a TECMP message of type 0x{message.message_type:02X} lists no entries, only "
            f"0x{LOGGING_STREAM:02X} (logging) and 0x{REPLAY_DATA:02X} (replay) do"
        )
    entries: list[Entry] = []
    start = _HEAD.size
    while any(payload[start:]):
        entry = _entry_at(payload, start, message.data_type)
        entries.append(entry)
        start += _ENTRY_HEAD.size + len(entry.data)
    return tuple(entries)


def can_data(entry: Entry) -> CanData:
    """Read the CAN message of an entry.

    Bytes behind the data, such as a checksum the device adds, are left out;
    they are still in `Entry.data`.

    Raises:
        ValueError: If the entry holds something else, or its lengths disagree.
    """
    if entry.data_type != CAN_DATA:
        raise ValueError(f"the entry holds data of type 0x{entry.data_type:04X}, not CAN data")
    if len(entry.data) < _CAN_HEAD.size:
        raise ValueError(
            f"CAN data starts with a head of {_CAN_HEAD.size} bytes, the entry has "
            f"{len(entry.data)}"
        )
    word, length = _CAN_HEAD.unpack_from(entry.data)
    behind = entry.data[_CAN_HEAD.size :]
    if len(behind) < length:
        raise ValueError(f"the CAN data names {length} bytes, the entry has {len(behind)}")
    return CanData(word & _IDENTIFIER, bool(word & _EXTENDED), behind[:length])


def _entry_at(payload: bytes, start: int, data_type: int) -> Entry:
    """Read the entry that starts at a byte of the message."""
    left = len(payload) - start
    if left < _ENTRY_HEAD.size:
        raise ValueError(
            f"a TECMP entry starts with a head of {_ENTRY_HEAD.size} bytes, "
            f"at byte {start} there are {left} left"
        )
    channel_id, stamp, length, flags = _ENTRY_HEAD.unpack_from(payload, start)
    left -= _ENTRY_HEAD.size
    if length > left:
        raise ValueError(
            f"the TECMP entry at byte {start} names {length} bytes of data, there are {left}"
        )
    first = start + _ENTRY_HEAD.size
    data = bytes(payload[first : first + length])
    return Entry(channel_id, stamp & _NANOSECONDS, stamp >> 62, data_type, flags, data)
