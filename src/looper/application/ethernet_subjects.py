"""What an expectation of an Ethernet bus says (looper-srv#41)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from looper.domain.checks import BusNothingRefused
from looper.domain.checks.ethernet_checks import FrameCount, FrameFilter
from looper.domain.model.readings import Bus

if TYPE_CHECKING:
    from looper.application.expectations import Expectations


class EthernetExpectation:
    """What is expected of one Ethernet bus."""

    def __init__(self, expectations: Expectations, bus: Bus) -> None:
        self._expectations = expectations
        self._bus = bus

    def carried(
        self,
        ethertype: int | None = None,
        *,
        at_least: int = 1,
        at_most: int | None = None,
        direction: str | None = None,
        source: bytes | None = None,
        vlan: int | None = None,
    ) -> Expectations:
        """Expect frames of one kind, at least and at most so many.

        ``check.ethernet().carried(ethertype=0x99FE, at_least=10)``. A frame
        nobody took is named and not counted.

        Args:
            ethertype: Only frames of this EtherType; left out, any.
            at_least: How many there have to be.
            at_most: How many there may be; left out, any number.
            direction: ``"outbound"`` for what the firmware sent,
                ``"inbound"`` for what reached it; left out, both.
            source: Only frames from this address, six bytes.
            vlan: Only frames of this VLAN.
        """
        wanted = FrameFilter(ethertype, direction, source, vlan)
        return self._expectations.add(
            FrameCount(self._bus.bus_id, self._bus.name, wanted, at_least, at_most)
        )

    def never_carried(self, ethertype: int, *, direction: str | None = None) -> Expectations:
        """Expect no frame of an EtherType at all."""
        return self.carried(ethertype, at_least=0, at_most=0, direction=direction)

    def nothing_refused(self) -> Expectations:
        """Expect every frame to have been taken: the link up, room in the queue and the buffer."""
        return self._expectations.add(BusNothingRefused(self._bus.bus_id, self._bus.name))
