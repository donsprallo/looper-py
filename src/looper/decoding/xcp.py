"""XCP on Ethernet: the packets in what a UDP socket sent or received.

A datagram holds one message or several. Each is a length and a counter of 16
bits, and an XCP packet of that length::

    from looper.decoding import xcp

    for message in xcp.decode(datagram):
        if xcp.answer_kind(message) is xcp.AnswerKind.ERROR:
            print(xcp.error_name(message))

That the length and the counter are little endian is **not confirmed against a
recording** of a real device. Where one has them the other way round, pass
``byte_order="big"``.

The bytes are those behind the UDP head, not the payload of an Ethernet frame,
which still has the IP and UDP heads in front.

Not read here: what the parameters of a command or an answer mean (their byte
order is agreed on in CONNECT), the measured values in a data packet (their
layout is set up by the tool), the filling some devices put between messages to
align them, and a TCP stream cut in the middle of a message.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from enum import Enum
from typing import Final, Literal

#: The order of the bytes in the length and the counter of a message.
ByteOrder = Literal["little", "big"]

_HEADS: Final = {"little": struct.Struct("<HH"), "big": struct.Struct(">HH")}
_HEAD_SIZE: Final = 4
_FIRST_COMMAND = 0xC0

_COMMANDS: Final = {
    0xFF: "CONNECT",
    0xFE: "DISCONNECT",
    0xFD: "GET_STATUS",
    0xFC: "SYNCH",
    0xFB: "GET_COMM_MODE_INFO",
    0xFA: "GET_ID",
    0xF9: "SET_REQUEST",
    0xF8: "GET_SEED",
    0xF7: "UNLOCK",
    0xF6: "SET_MTA",
    0xF5: "UPLOAD",
    0xF4: "SHORT_UPLOAD",
    0xF3: "BUILD_CHECKSUM",
    0xF2: "TRANSPORT_LAYER_CMD",
    0xF1: "USER_CMD",
    0xF0: "DOWNLOAD",
    0xEF: "DOWNLOAD_NEXT",
    0xEE: "DOWNLOAD_MAX",
    0xED: "SHORT_DOWNLOAD",
    0xEC: "MODIFY_BITS",
    0xEB: "SET_CAL_PAGE",
    0xEA: "GET_CAL_PAGE",
    0xE9: "GET_PAG_PROCESSOR_INFO",
    0xE8: "GET_SEGMENT_INFO",
    0xE7: "GET_PAGE_INFO",
    0xE6: "SET_SEGMENT_MODE",
    0xE5: "GET_SEGMENT_MODE",
    0xE4: "COPY_CAL_PAGE",
    0xE3: "CLEAR_DAQ_LIST",
    0xE2: "SET_DAQ_PTR",
    0xE1: "WRITE_DAQ",
    0xE0: "SET_DAQ_LIST_MODE",
    0xDF: "GET_DAQ_LIST_MODE",
    0xDE: "START_STOP_DAQ_LIST",
    0xDD: "START_STOP_SYNCH",
    0xDC: "GET_DAQ_CLOCK",
    0xDB: "READ_DAQ",
    0xDA: "GET_DAQ_PROCESSOR_INFO",
    0xD9: "GET_DAQ_RESOLUTION_INFO",
    0xD8: "GET_DAQ_LIST_INFO",
    0xD7: "GET_DAQ_EVENT_INFO",
    0xD6: "FREE_DAQ",
    0xD5: "ALLOC_DAQ",
    0xD4: "ALLOC_ODT",
    0xD3: "ALLOC_ODT_ENTRY",
    0xD2: "PROGRAM_START",
    0xD1: "PROGRAM_CLEAR",
    0xD0: "PROGRAM",
    0xCF: "PROGRAM_RESET",
    0xCE: "GET_PGM_PROCESSOR_INFO",
    0xCD: "GET_SECTOR_INFO",
    0xCC: "PROGRAM_PREPARE",
    0xCB: "PROGRAM_FORMAT",
    0xCA: "PROGRAM_NEXT",
    0xC9: "PROGRAM_MAX",
    0xC8: "PROGRAM_VERIFY",
    0xC7: "WRITE_DAQ_MULTIPLE",
}

_ERRORS: Final = {
    0x00: "CMD_SYNCH",
    0x10: "CMD_BUSY",
    0x11: "DAQ_ACTIVE",
    0x12: "PGM_ACTIVE",
    0x20: "CMD_UNKNOWN",
    0x21: "CMD_SYNTAX",
    0x22: "OUT_OF_RANGE",
    0x23: "WRITE_PROTECTED",
    0x24: "ACCESS_DENIED",
    0x25: "ACCESS_LOCKED",
    0x26: "PAGE_NOT_VALID",
    0x27: "MODE_NOT_VALID",
    0x28: "SEGMENT_NOT_VALID",
    0x29: "SEQUENCE",
    0x2A: "DAQ_CONFIG",
    0x30: "MEMORY_OVERFLOW",
    0x31: "GENERIC",
    0x32: "VERIFY",
}


class AnswerKind(Enum):
    """What a packet from the device to the tool is, by its first byte."""

    RESPONSE = 0xFF
    ERROR = 0xFE
    EVENT = 0xFD
    SERVICE = 0xFC
    DATA = 0x00


@dataclass(frozen=True)
class Message:
    """One XCP packet and the counter it was sent with.

    `packet_id` is the first byte of `packet`. What it means depends on who
    sent it, which the bytes do not say: `command_name` reads it for the tool,
    `answer_kind` for the device.
    """

    counter: int
    packet: bytes

    @property
    def packet_id(self) -> int:
        """The first byte of the packet."""
        return self.packet[0]


def decode(datagram: bytes, byte_order: ByteOrder = "little") -> tuple[Message, ...]:
    """Read the messages of a datagram, in their order.

    Args:
        datagram: What follows the UDP head.
        byte_order: That of the length and the counter in front of each packet.
            The default is not confirmed against a recording of a real device.

    Raises:
        ValueError: If a length does not fit the bytes.
    """
    messages: list[Message] = []
    start = 0
    while start < len(datagram):
        message = _message_at(datagram, start, _HEADS[byte_order])
        messages.append(message)
        start += _HEAD_SIZE + len(message.packet)
    return tuple(messages)


def command_name(message: Message) -> str | None:
    """The command of a packet from the tool, such as ``CONNECT``.

    Returns:
        `None` for a packet that stimulates the device and is no command.

    Raises:
        ValueError: If the command is none of those known here.
    """
    if message.packet_id < _FIRST_COMMAND:
        return None
    name = _COMMANDS.get(message.packet_id)
    if name is None:
        raise ValueError(f"0x{message.packet_id:02X} is no XCP command known here")
    return name


def answer_kind(message: Message) -> AnswerKind:
    """What a packet from the device is: an answer, an event or measured data."""
    if message.packet_id < AnswerKind.SERVICE.value:
        return AnswerKind.DATA
    return AnswerKind(message.packet_id)


def error_name(message: Message) -> str:
    """The error a device answers with, such as ``CMD_UNKNOWN``.

    Raises:
        ValueError: If the packet is no error, has no code or one unknown here.
    """
    if answer_kind(message) is not AnswerKind.ERROR:
        raise ValueError(f"an XCP packet that starts with 0x{message.packet_id:02X} is no error")
    if len(message.packet) < 2:
        raise ValueError("the XCP error packet ends before its error code")
    code = message.packet[1]
    if code not in _ERRORS:
        raise ValueError(f"0x{code:02X} is no XCP error code known here")
    return _ERRORS[code]


def _message_at(datagram: bytes, start: int, head: struct.Struct) -> Message:
    """Read the message that starts at a byte of the datagram."""
    left = len(datagram) - start
    if left < head.size:
        raise ValueError(
            f"an XCP message starts with a head of {head.size} bytes, "
            f"at byte {start} there are {left} left"
        )
    length, counter = head.unpack_from(datagram, start)
    left -= head.size
    if length == 0:
        raise ValueError(f"the XCP message at byte {start} names 0 bytes, a packet has at least 1")
    if length > left:
        raise ValueError(f"the XCP message at byte {start} names {length} bytes, there are {left}")
    first = start + head.size
    return Message(counter, bytes(datagram[first : first + length]))
