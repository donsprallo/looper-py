"""One kind of event of the whole recording: edges, calls, task switches, or frames of a bus.

`EventPage` is what every reading of the stream carries. The calls the
firmware makes and the switches between its tasks are many, and most tests
want none of them, so they are read apart and only when asked for.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from looper.domain.model.call_sites import UNKNOWN_CALL_SITE, PinChange
from looper.domain.model.event_loss import EventLoss
from looper.domain.model.readings import Exchange
from looper.domain.model.tasks import TaskSwitch


@dataclass(frozen=True)
class FirmwareCall:
    """One call of the firmware into its hardware layer.

    Attributes:
        function: The adapter function called, ``adapter_blinky_gpio_set``.
        peripheral: What it belongs to, as the server names it; may be empty.
        sim_us: When, in simulated microseconds.
        call_site: The firmware's line that called, as a link-time address
            `Simulation.call_sites` names; 0 when nobody knows.
        event_seq: Its place in the event stream.
    """

    function: str
    peripheral: str = ""
    sim_us: int = 0
    call_site: int = UNKNOWN_CALL_SITE
    event_seq: int = 0


@dataclass(frozen=True)
class JournalSelection:
    """Which events to read, and from when to when.

    Attributes:
        kind: ``pins``, ``calls``, ``task switches`` or ``frames``.
        since_us: The first simulated microsecond read.
        until_us: The last simulated microsecond read.
        pin_ids: For ``pins``: these pins; empty for every one.
        functions: For ``calls``: these functions; empty for every one.
        bus_ids: For ``frames``: these buses; empty for every one.
        bus_addresses: For ``frames``: these addresses, on an Ethernet bus
            the EtherTypes; empty for every one.
    """

    kind: str
    since_us: int = 0
    until_us: int = 0
    pin_ids: tuple[int, ...] = ()
    functions: tuple[str, ...] = ()
    bus_ids: tuple[int, ...] = ()
    bus_addresses: tuple[int, ...] = ()


@dataclass(frozen=True)
class JournalPage:
    """One page of the selected events.

    Attributes:
        pin_changes: The pins that changed level.
        calls: The calls into the hardware layer.
        task_switches: The scheduler's switches.
        frames: The exchanges on the buses.
        next_event_seq: Where the next page begins; a page can be empty
            while more events follow.
        sim_now_us: How far the recording had got when the page was cut.
        lost: The events of the stretch nobody can read any more.
        epoch_changed: Whether the recording was cleared meanwhile.
    """

    pin_changes: tuple[PinChange, ...] = ()
    calls: tuple[FirmwareCall, ...] = ()
    task_switches: tuple[TaskSwitch, ...] = ()
    frames: tuple[Exchange, ...] = ()
    next_event_seq: int = 0
    sim_now_us: int = 0
    lost: EventLoss = field(default_factory=EventLoss)
    epoch_changed: bool = False
