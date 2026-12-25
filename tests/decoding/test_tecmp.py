"""TECMP messages, put together by hand.

The offsets, widths, message types and data types are those of the public
dissector of Wireshark (epan/dissectors/packet-tecmp.c). No byte below is a
recording of a real device.
"""

from __future__ import annotations

import pytest

from looper.decoding import tecmp

# Device 0x0010, counter 7, version 3, logging stream (3), CAN data (2),
# two reserved bytes, device flags 0x0003.
HEAD = bytes.fromhex("0010 0007 03 03 0002 0000 0003")

# Channel 1; 10 000 000 ns = 0x989680; 7 bytes of data; data flags 0x0001.
# The data: identifier 0x120, 2 bytes, 0x0005.
FIRST = bytes.fromhex("00000001 0000000000989680 0007 0001 00000120 02 0005")

# Channel 0x0102; the timestamp 1 with the topmost bit set; 6 bytes; no flags.
# The data: identifier 0x18FF1234 with the bit for 29 bits (0x80000000), 1 byte.
SECOND = bytes.fromhex("00000102 8000000000000001 0006 0000 98FF1234 01 AA")


def with_type(message_type: int) -> bytes:
    """The head with another message type, its sixth byte."""
    return HEAD[:5] + bytes([message_type]) + HEAD[6:]


def test_the_head_says_who_sent_the_message() -> None:
    head = tecmp.head(HEAD)

    assert head == tecmp.Head(0x10, 7, 3, tecmp.LOGGING_STREAM, tecmp.CAN_DATA, 3)
    assert head.lists_entries


def test_entries_follow_each_other() -> None:
    first, second = tecmp.decode(HEAD + FIRST + SECOND)

    assert (first.channel_id, first.timestamp_ns, first.timestamp_flags) == (1, 10_000_000, 0)
    assert (first.data_flags, first.data) == (1, bytes.fromhex("00000120020005"))
    assert (second.channel_id, second.timestamp_ns, second.timestamp_flags) == (0x102, 1, 0b10)


def test_a_replay_message_is_read_as_a_logging_one() -> None:
    assert tecmp.decode(with_type(tecmp.REPLAY_DATA) + FIRST) == tecmp.decode(HEAD + FIRST)


@pytest.mark.parametrize("filling", [0, 11, 16, 40])
def test_the_filling_of_a_short_frame_is_no_entry(filling: int) -> None:
    assert len(tecmp.decode(HEAD + FIRST + bytes(filling))) == 1


def test_a_message_without_entries_has_none() -> None:
    assert tecmp.decode(HEAD) == ()


def test_can_data_has_an_identifier_and_bytes() -> None:
    first, second = tecmp.decode(HEAD + FIRST + SECOND)

    assert tecmp.can_data(first) == tecmp.CanData(0x120, extended=False, data=b"\x00\x05")
    assert tecmp.can_data(second) == tecmp.CanData(0x18FF1234, extended=True, data=b"\xaa")


def test_what_follows_the_can_data_is_left_out() -> None:
    # 9 bytes instead of 7: two more behind the two the CAN head names.
    longer = FIRST[:13] + b"\x09" + FIRST[14:] + b"\xbe\xef"

    (entry,) = tecmp.decode(HEAD + longer)

    assert entry.data[-2:] == b"\xbe\xef"
    assert tecmp.can_data(entry).data == b"\x00\x05"


@pytest.mark.parametrize(
    ("payload", "sentence"),
    [
        (HEAD[:11], "a TECMP message starts with a head of 12 bytes, these are 11"),
        (HEAD + FIRST[:15], "head of 16 bytes, at byte 12 there are 15 left"),
        (HEAD + FIRST[:-1], "the TECMP entry at byte 12 names 7 bytes of data, there are 6"),
        (HEAD + FIRST + b"\x01", "at byte 35 there are 1 left"),
        (with_type(1) + FIRST, "a TECMP message of type 0x01 lists no entries"),
    ],
)
def test_a_message_that_does_not_fit_is_refused_with_a_sentence(
    payload: bytes, sentence: str
) -> None:
    with pytest.raises(ValueError, match=sentence):
        tecmp.decode(payload)


@pytest.mark.parametrize(
    ("data_type", "data", "sentence"),
    [
        (4, b"", "the entry holds data of type 0x0004, not CAN data"),
        (2, bytes(4), "a head of 5 bytes, the entry has 4"),
        (2, bytes.fromhex("00000120 03 0005"), "names 3 bytes, the entry has 2"),
    ],
)
def test_an_entry_that_is_no_can_data_is_refused(
    data_type: int, data: bytes, sentence: str
) -> None:
    with pytest.raises(ValueError, match=sentence):
        tecmp.can_data(tecmp.Entry(1, 0, 0, data_type, 0, data))
