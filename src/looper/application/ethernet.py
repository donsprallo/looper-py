"""The Ethernet buses of a simulation from a test (looper-srv#41).

`Simulation.ethernet` hands out one of these. The bus it is about is looked
up when it is used, so that a test can keep it over a restart.
"""

from __future__ import annotations

from looper.application.bus_naming import bus_named
from looper.application.journal_reading import journal_pages
from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model import Exchange
from looper.domain.model.ethernet import EthernetFrame, RecordedFrame, data_offset_of
from looper.domain.model.journal import JournalSelection
from looper.domain.model.readings import Bus

KIND = "ethernet"


def ethernet_bus(inspector: Inspector, name: str = "") -> Bus:
    """The Ethernet bus of a name, or the only one there is.

    Raises:
        SimulationRefusedError: If there is none, if there are several and
            none was named, or if the bus named carries something else.
    """
    if name:
        named = bus_named(inspector, name)
        if named.kind == KIND:
            return named
        raise SimulationRefusedError(f"{name} is no Ethernet bus; it is of the kind {named.kind!r}")
    buses = [bus for bus in inspector.read_buses() if bus.kind == KIND]
    if not buses:
        raise SimulationRefusedError("the firmware registered no Ethernet bus")
    if len(buses) > 1:
        known = ", ".join(sorted(bus.name for bus in buses))
        raise SimulationRefusedError(f"there are several Ethernet buses, {known}: name one of them")
    return buses[0]


class Ethernet:
    """One Ethernet bus: what crossed it, and a frame for it."""

    def __init__(self, inspector: Inspector, bus_name: str = "") -> None:
        self._inspector = inspector
        self._bus_name = bus_name

    def on(self, bus_name: str) -> Ethernet:
        """The same for the bus the firmware calls `bus_name`, where it has several."""
        return Ethernet(self._inspector, bus_name)

    @property
    def bus(self) -> Bus:
        """The bus itself, with its name, its number and how its link stands now.

        ``simulation.ethernet.bus.link_up`` is read anew each time.

        Raises:
            SimulationRefusedError: If there is no such Ethernet bus, or
                there are several and none was named.
        """
        return ethernet_bus(self._inspector, self._bus_name)

    def frames(
        self, ethertype: int | None = None, *, since_us: int = 0
    ) -> tuple[RecordedFrame, ...]:
        """Every recorded frame of the bus, in both directions, oldest first.

        ``[frame.sim_us for frame in simulation.ethernet.frames(0x99FE)]`` is
        when the frames of one EtherType went out. The server picks them out
        of the recording, so that a busy bus costs only the frames asked for.
        No socket and no network of this computer is involved.

        Args:
            ethertype: Only the frames of this EtherType, read behind a VLAN tag.
            since_us: Only from this simulated microsecond on.

        Raises:
            SimulationRefusedError: If there is no such bus, or another
                client cleared the recording meanwhile.
        """
        addresses = () if ethertype is None else (ethertype,)
        wanted = JournalSelection(
            "frames", since_us, bus_ids=(self.bus.bus_id,), bus_addresses=addresses
        )
        exchanges = (one for page in journal_pages(self._inspector, wanted) for one in page.frames)
        return tuple(_frame_of(one) for one in exchanges)

    def inject(self, frame: EthernetFrame | bytes) -> None:
        """Send a frame to the firmware, as the other end of the cable would.

        It arrives in the next pass of the firmware, so let time pass after
        it. Bytes are a whole frame from its destination address on, such as
        `RecordedFrame.raw` of a frame recorded before.

        Raises:
            SimulationRefusedError: If there is no such bus, or it cannot
                carry the frame: 14 to 1518 bytes; the message says why.
        """
        raw = frame.raw if isinstance(frame, EthernetFrame) else bytes(frame)
        self._inspector.send_ethernet_frame(self.bus.bus_id, raw)


def _frame_of(exchange: Exchange) -> RecordedFrame:
    """An exchange of an Ethernet bus as the frame it is."""
    head = exchange.ethernet
    if head is None:
        raise ValueError("an exchange without the head of a frame is none of an Ethernet bus")
    data_offset = data_offset_of(head)
    return RecordedFrame(
        sim_us=exchange.sim_us,
        direction=exchange.direction,
        destination=head.destination,
        source=head.source,
        ethertype=head.ethertype,
        vlan=head.vlan,
        payload=exchange.payload[data_offset:],
        raw=exchange.payload,
        length=exchange.length,
        accepted=exchange.accepted,
        event_seq=exchange.event_seq,
        call_site=exchange.call_site,
        data_offset=data_offset,
        destination_text=head.destination_text,
        loss=head.loss,
        refused_text=exchange.refused_text,
    )
