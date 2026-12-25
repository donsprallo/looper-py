"""What one can expect of an Ethernet bus (looper-srv#41)."""

from __future__ import annotations

from dataclasses import dataclass

from looper.domain.checks.check import Check
from looper.domain.model import Exchange, Observation, Outcome


@dataclass(frozen=True)
class FrameFilter:
    """Which frames on an Ethernet bus an expectation is about.

    Attributes:
        ethertype: The EtherType to match, behind a VLAN tag; ``None`` matches any.
        direction: ``outbound`` for what the firmware sent, ``inbound`` for
            what reached it; ``None`` matches both.
        source: The address it comes from, six bytes; ``None`` matches any.
        vlan: The number of its VLAN; ``None`` matches any and none.
    """

    ethertype: int | None = None
    direction: str | None = None
    source: bytes | None = None
    vlan: int | None = None

    def matches(self, exchange: Exchange) -> bool:
        """Whether one exchange is one of the frames meant."""
        head = exchange.ethernet
        if head is None:
            return False
        pairs = (
            (self.ethertype, head.ethertype),
            (self.direction, exchange.direction),
            (self.source, head.source),
            (self.vlan, head.vlan),
        )
        return all(wanted is None or wanted == seen for wanted, seen in pairs)

    def describe(self, name: str) -> str:
        """The subject of the outcome, as a reader would say it."""
        parts = [name]
        if self.ethertype is not None:
            parts.append(f"0x{self.ethertype:04X}")
        if self.direction is not None:
            parts.append(self.direction)
        if self.source is not None:
            parts.append(f"from {self.source.hex(':')}")
        if self.vlan is not None:
            parts.append(f"on VLAN {self.vlan}")
        return " ".join(parts)


@dataclass(frozen=True)
class FrameCount(Check):
    """An Ethernet bus carried between so many frames of one kind."""

    bus_id: int
    name: str
    wanted: FrameFilter
    at_least: int
    at_most: int | None = None

    def evaluate(self, observed: Observation) -> Outcome:
        """Count the frames that crossed; one nobody took did not get across."""
        meant = [one for one in observed.exchanges_on(self.bus_id) if self.wanted.matches(one)]
        count = sum(one.accepted for one in meant)
        met = count >= self.at_least and (self.at_most is None or count <= self.at_most)
        seen = f"{count}" + _refused_note(meant) + observed.exchange_loss_note
        return Outcome(self.wanted.describe(self.name), self._expected(), seen, met=met)

    def _expected(self) -> str:
        if self.at_most is None:
            return f"at least {self.at_least} frames"
        if self.at_most == 0:
            return "no frame"
        return f"{self.at_least} to {self.at_most} frames"


def _refused_note(frames: list[Exchange]) -> str:
    """How many frames nobody took, and why, each reason once in the server's words."""
    refused = [one for one in frames if not one.accepted]
    if not refused:
        return ""
    reasons = " ".join(dict.fromkeys(one.refused_text for one in refused if one.refused_text))
    return f", and {len(refused)} refused" + (f" ({reasons})" if reasons else "")
