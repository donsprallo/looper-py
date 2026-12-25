"""MAC frames: one a test sends, and one the recording holds (looper-srv#41).

A frame is written as it stands on the wire without preamble and check
sequence: destination, source, an optional VLAN tag, the EtherType, the
payload. Addresses are the six bytes; `mac_address` reads the usual notation.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

MAC_ADDRESS_BYTES = 6
#: The EtherType that says a VLAN tag follows, IEEE 802.1Q.
VLAN_TAG = 0x8100
#: The bytes in front of the payload, without and with a VLAN tag.
HEAD_BYTES = 14
TAGGED_HEAD_BYTES = 18
#: The highest number a VLAN may have: twelve bits.
HIGHEST_VLAN = 0xFFF


def mac_address(text: str) -> bytes:
    """The six bytes of an address written ``02:00:00:00:00:10`` or ``02-00-00-00-00-10``.

    Raises:
        ValueError: If the text is no such address.
    """
    parts = text.replace("-", ":").split(":")
    if len(parts) != MAC_ADDRESS_BYTES or any(len(part) != 2 for part in parts):
        raise ValueError(f"{text!r} is no MAC address; it is written 02:00:00:00:00:10")
    return bytes.fromhex("".join(parts))


@dataclass(frozen=True)
class EthernetFrame:
    """A frame a test sends to the firmware.

    It arrives as it is written here: a payload too short for a frame on a
    real wire is not filled up to 60 bytes.

    Attributes:
        destination: The address it is for, six bytes.
        source: The address it comes from, six bytes.
        ethertype: What the payload is, ``0x0800`` for IPv4.
        payload: The bytes behind the EtherType.
        vlan: The number of its VLAN, 0 to 4095; None sends it without a tag.

    Raises:
        ValueError: If an address is not six bytes, or a number does not fit its field.
    """

    destination: bytes
    source: bytes
    ethertype: int
    payload: bytes = b""
    vlan: int | None = None

    def __post_init__(self) -> None:
        """Refuse what cannot be written as a frame."""
        for name, address in (("destination", self.destination), ("source", self.source)):
            if len(address) != MAC_ADDRESS_BYTES:
                raise ValueError(f"the {name} has {len(address)} bytes; a MAC address has six")
        if not 0 <= self.ethertype <= 0xFFFF:
            raise ValueError(f"{self.ethertype:#x} is no EtherType; it has 16 bits")
        if self.vlan is not None and not 0 <= self.vlan <= HIGHEST_VLAN:
            raise ValueError(f"{self.vlan} is no VLAN; they go from 0 to {HIGHEST_VLAN}")

    @property
    def raw(self) -> bytes:
        """The whole frame, from the destination address on."""
        tag = b"" if self.vlan is None else _two_bytes(VLAN_TAG) + _two_bytes(self.vlan)
        head = bytes(self.destination) + bytes(self.source) + tag + _two_bytes(self.ethertype)
        return head + bytes(self.payload)


class EthernetLoss(StrEnum):
    """Why nobody took a frame; `RecordedFrame.refused_text` says it in words."""

    #: The link was down, or went down while the frame was on the wire.
    LINK_DOWN = "link_down"
    #: The firmware's buffer was shorter than the frame.
    BUFFER_TOO_SHORT = "buffer_too_short"
    #: The bus held as many frames as it can in that direction.
    QUEUE_FULL = "queue_full"


@dataclass(frozen=True)
class EthernetHead:
    """What the server read out of the head of a recorded frame.

    Attributes:
        destination: The address it is for, six bytes.
        source: The address it comes from, six bytes.
        ethertype: What the payload is, read behind a VLAN tag.
        vlan: The number of its VLAN; None for a frame without a tag, 0 for
            one whose tag gives a priority alone.
        data_offset: Where the payload begins in the frame; 0 from a server
            that does not say it.
        destination_text: ``broadcast`` or ``multicast``; empty for the
            address of one station.
        loss: Why nobody took the frame; None when it was taken, or when the
            simulation's looper-rt does not say why.
    """

    destination: bytes
    source: bytes
    ethertype: int
    vlan: int | None = None
    data_offset: int = 0
    destination_text: str = ""
    loss: EthernetLoss | None = None


@dataclass(frozen=True)
class RecordedFrame:
    """A frame that crossed an Ethernet bus, as the recording holds it.

    Attributes:
        sim_us: When, in simulated microseconds.
        direction: ``outbound`` when the firmware sent it, ``inbound`` otherwise.
        destination: The address it is for, six bytes.
        source: The address it comes from, six bytes.
        ethertype: What the payload is, read behind a VLAN tag.
        vlan: The number of its VLAN; None for a frame without a tag.
        payload: The bytes behind the EtherType, with the zeros a sender
            filled a short frame up with.
        raw: The whole frame, from the destination address on.
        length: How long the frame was. More than `raw` has when
            ``[ethernet] keep_bytes`` of looper.toml cut what is kept.
        accepted: Whether it was taken: not when the link was down, the
            queue full or the firmware's buffer too small.
        event_seq: Its place in the event stream.
        call_site: The firmware's line that sent it, as a link-time address
            `Simulation.call_sites` names; 0 when nobody knows.
        data_offset: Where the payload begins in `raw`: 14, behind a VLAN tag 18.
        destination_text: ``broadcast`` or ``multicast``; empty for the
            address of one station.
        loss: Why nobody took it; None when it was taken, or when the
            simulation's looper-rt does not say why.
        refused_text: The same in the server's words, ``The link was down.``;
            empty when it was taken.
    """

    sim_us: int
    direction: str
    destination: bytes
    source: bytes
    ethertype: int
    vlan: int | None
    payload: bytes
    raw: bytes
    length: int
    accepted: bool = True
    event_seq: int = 0
    call_site: int = 0
    data_offset: int = HEAD_BYTES
    destination_text: str = ""
    loss: EthernetLoss | None = None
    refused_text: str = ""

    @property
    def is_cut(self) -> bool:
        """Whether the recording kept only the first bytes of it."""
        return len(self.raw) < self.length


def data_offset_of(head: EthernetHead) -> int:
    """Where the payload begins, as the server says, or by the tag where it does not."""
    return head.data_offset or (HEAD_BYTES if head.vlan is None else TAGGED_HEAD_BYTES)


def _two_bytes(number: int) -> bytes:
    """A number as the wire has it, the high byte first."""
    return number.to_bytes(2, "big")
