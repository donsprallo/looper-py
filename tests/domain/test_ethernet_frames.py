"""MAC frames as bytes, and what one can expect of them (looper-srv#41)."""

from __future__ import annotations

from dataclasses import replace

import pytest

from looper import EthernetFrame, Exchange, mac_address
from looper.domain.checks.ethernet_checks import FrameCount, FrameFilter
from looper.domain.model import Observation
from looper.domain.model.ethernet import EthernetHead, data_offset_of

NODE = mac_address("02:00:00:00:00:10")
CLIENT = mac_address("02-00-00-00-00-99")


def test_an_address_is_read_in_both_notations() -> None:
    assert (NODE, CLIENT) == (b"\x02\0\0\0\0\x10", b"\x02\0\0\0\0\x99")


@pytest.mark.parametrize("text", ["", "02:00:00:00:00", "2:0:0:0:0:10", "02:00:00:00:00:gg"])
def test_what_is_no_address_is_refused(text: str) -> None:
    with pytest.raises(ValueError):
        mac_address(text)


def test_a_frame_is_written_as_the_wire_has_it() -> None:
    plain = EthernetFrame(NODE, CLIENT, 0x0800, b"\x45")
    tagged = EthernetFrame(NODE, CLIENT, 0x0800, b"\x45", vlan=5)

    assert plain.raw == NODE + CLIENT + b"\x08\x00\x45"
    assert tagged.raw == NODE + CLIENT + b"\x81\x00\x00\x05\x08\x00\x45"


@pytest.mark.parametrize(
    ("fields", "words"),
    [
        ({"source": b"\x02"}, "the source has 1 bytes"),
        ({"ethertype": 0x10000}, "0x10000 is no EtherType"),
        ({"vlan": 4096}, "4096 is no VLAN"),
    ],
)
def test_a_frame_that_cannot_be_written_is_refused(fields: dict[str, object], words: str) -> None:
    whole: dict[str, object] = {"destination": NODE, "source": CLIENT, "ethertype": 0x0800}
    with pytest.raises(ValueError, match=words):
        EthernetFrame(**(whole | fields))  # type: ignore[arg-type]


def exchange(
    ethertype: int, *, accepted: bool = True, vlan: int | None = None, direction: str = "outbound"
) -> Exchange:
    return Exchange(
        bus_id=1,
        sim_us=0,
        address=ethertype,
        display_address=f"0x{ethertype:X}",
        direction=direction,
        payload=bytes(60),
        response=b"",
        length=60,
        accepted=accepted,
        event_seq=0,
        ethernet=EthernetHead(NODE, CLIENT, ethertype, vlan),
    )


FRAMES = Observation(
    samples=(),
    timings=(),
    elapsed_seconds=1.0,
    exchanges=(
        exchange(0x99FE),
        exchange(0x99FE, accepted=False),
        exchange(0x99FE, vlan=5),
        exchange(0x0806, direction="inbound"),
    ),
)


@pytest.mark.parametrize(
    ("wanted", "at_least", "at_most", "line"),
    [
        (
            FrameFilter(0x99FE),
            2,
            None,
            "ok    ETH0 0x99FE: expected at least 2 frames, saw 2, and 1 refused",
        ),
        (
            FrameFilter(0x99FE, vlan=5),
            2,
            3,
            "FAIL  ETH0 0x99FE on VLAN 5: expected 2 to 3 frames, saw 1",
        ),
        (FrameFilter(0x0806, "outbound"), 0, 0, "ok    ETH0 0x0806 outbound: expected no frame"),
        (
            FrameFilter(source=CLIENT),
            1,
            None,
            "ok    ETH0 from 02:00:00:00:00:99: expected at least 1 frames, saw 3",
        ),
        (FrameFilter(source=NODE), 0, 0, "ok    ETH0 from 02:00:00:00:00:10: expected no frame"),
    ],
)
def test_the_frames_of_one_kind_are_counted(
    wanted: FrameFilter, at_least: int, at_most: int | None, line: str
) -> None:
    outcome = FrameCount(1, "ETH0", wanted, at_least, at_most).evaluate(FRAMES)

    assert outcome.line.startswith(line)


def test_a_count_says_once_why_frames_were_refused() -> None:
    down = replace(exchange(0x99FE, accepted=False), refused_text="The link was down.")
    observed = replace(FRAMES, exchanges=(down, down))

    outcome = FrameCount(1, "ETH0", FrameFilter(0x99FE), at_least=1).evaluate(observed)

    assert outcome.line.endswith("saw 0, and 2 refused (The link was down.)")


@pytest.mark.parametrize(
    ("head", "offset"),
    [
        (EthernetHead(NODE, CLIENT, 0x99FE), 14),
        (EthernetHead(NODE, CLIENT, 0x99FE, vlan=5), 18),
        (EthernetHead(NODE, CLIENT, 0x99FE, vlan=5, data_offset=22), 22),
    ],
)
def test_the_payload_begins_where_the_server_says_or_behind_the_tag(
    head: EthernetHead, offset: int
) -> None:
    assert data_offset_of(head) == offset
