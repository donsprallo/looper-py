"""What the port takes for an Ethernet bus (looper-srv#41).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. Its frames are read like every other exchange.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class EthernetInspector(ABC):
    """``SendBusMessage`` with a whole frame."""

    @abstractmethod
    def send_ethernet_frame(self, bus_id: int, raw: bytes) -> None:
        """Put one frame on an Ethernet bus, from its destination address on.

        Raises:
            SimulationRefusedError: If the bus takes no frames, or the bytes
                are too few or too many for one; the message says which.
        """
