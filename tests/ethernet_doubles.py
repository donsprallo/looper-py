"""The scripted inspector's Ethernet: the frames a test sent (looper-srv#41)."""

from __future__ import annotations


class ScriptedEthernet:
    """Writes down every frame put on a bus."""

    def __init__(self) -> None:
        self.frames_sent: list[tuple[int, bytes]] = []

    def send_ethernet_frame(self, bus_id: int, raw: bytes) -> None:
        self.frames_sent.append((bus_id, raw))
