"""XCP on Ethernet, put together by hand.

The packet identifiers, commands and error codes are those of the public header
of Vector's XCPlite (src/xcp.h). The head, a length and a counter of 16 bits,
is little endian unless a test says otherwise; no recording of a real device
confirms that, and no byte below is one.
"""

from __future__ import annotations

import pytest

from looper.decoding import xcp

# 2 bytes, counter 0: CONNECT (0xFF) in the normal mode (0x00).
CONNECT = bytes.fromhex("0200 0000 FF 00")

# 2 bytes, counter 0x0102: an error (0xFE), the command is unknown (0x20).
UNKNOWN = bytes.fromhex("0200 0201 FE 20")

# 3 bytes, counter 0x0103: measured data, its identifier is 0x05.
MEASURED = bytes.fromhex("0300 0301 05 1122")


def message(*packet: int) -> xcp.Message:
    """A packet as `decode` hands it out."""
    return xcp.Message(0, bytes(packet))


def test_a_command_is_read() -> None:
    (connect,) = xcp.decode(CONNECT)

    assert connect == xcp.Message(counter=0, packet=b"\xff\x00")
    assert xcp.command_name(connect) == "CONNECT"


def test_a_datagram_holds_several_messages() -> None:
    error, measured = xcp.decode(UNKNOWN + MEASURED)

    assert (error.counter, measured.counter) == (0x0102, 0x0103)
    assert xcp.answer_kind(error) is xcp.AnswerKind.ERROR
    assert xcp.error_name(error) == "CMD_UNKNOWN"
    assert xcp.answer_kind(measured) is xcp.AnswerKind.DATA
    assert measured.packet == b"\x05\x11\x22"


def test_the_head_can_be_big_endian() -> None:
    # The same as UNKNOWN: 2 bytes, counter 0x0102, only the head turned round.
    turned = bytes.fromhex("0002 0102 FE 20")

    assert xcp.decode(turned, byte_order="big") == xcp.decode(UNKNOWN)
    with pytest.raises(ValueError, match="names 512 bytes, there are 2"):
        xcp.decode(turned)


def test_an_empty_datagram_has_no_message() -> None:
    assert xcp.decode(b"") == ()


@pytest.mark.parametrize(
    ("packet_id", "kind"),
    [
        (0xFF, xcp.AnswerKind.RESPONSE),
        (0xFE, xcp.AnswerKind.ERROR),
        (0xFD, xcp.AnswerKind.EVENT),
        (0xFC, xcp.AnswerKind.SERVICE),
        (0xFB, xcp.AnswerKind.DATA),
        (0x00, xcp.AnswerKind.DATA),
    ],
)
def test_the_first_byte_of_an_answer_says_its_kind(packet_id: int, kind: xcp.AnswerKind) -> None:
    assert xcp.answer_kind(message(packet_id)) is kind


def test_a_packet_below_the_commands_stimulates() -> None:
    assert xcp.command_name(message(0xBF)) is None
    with pytest.raises(ValueError, match="0xC2 is no XCP command known here"):
        xcp.command_name(message(0xC2))


@pytest.mark.parametrize(
    ("datagram", "sentence"),
    [
        (CONNECT[:3], "a head of 4 bytes, at byte 0 there are 3 left"),
        (CONNECT[:5], "the XCP message at byte 0 names 2 bytes, there are 1"),
        (CONNECT + UNKNOWN[:5], "the XCP message at byte 6 names 2 bytes, there are 1"),
        (bytes(4), "the XCP message at byte 0 names 0 bytes, a packet has at least 1"),
    ],
)
def test_a_length_that_does_not_fit_is_refused_with_a_sentence(
    datagram: bytes, sentence: str
) -> None:
    with pytest.raises(ValueError, match=sentence):
        xcp.decode(datagram)


@pytest.mark.parametrize(
    ("packet", "sentence"),
    [
        ((0xFF,), "starts with 0xFF is no error"),
        ((0xFE,), "ends before its error code"),
        ((0xFE, 0x99), "0x99 is no XCP error code known here"),
    ],
)
def test_a_packet_without_a_known_error_is_refused(packet: tuple[int, ...], sentence: str) -> None:
    with pytest.raises(ValueError, match=sentence):
        xcp.error_name(message(*packet))
