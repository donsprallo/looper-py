"""One kind of event read out of the whole recording: a pin's edges, the calls, the task switches.

`EventPage` is what every reading of the stream carries. The calls the
firmware makes and the switches between its tasks are many, and most tests
want none of them, so they are read apart and only when asked for.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from looper.domain.model.call_sites import PinChange
from looper.domain.model.event_loss import EventLoss


@dataclass(frozen=True)
class JournalSelection:
    """Which events to read, and from when to when.

    Attributes:
        kind: ``pins``.
        since_us: The first simulated microsecond read.
        until_us: The last simulated microsecond read.
        pin_ids: For ``pins``: these pins; empty for every one.
    """

    kind: str
    since_us: int = 0
    until_us: int = 0
    pin_ids: tuple[int, ...] = ()


@dataclass(frozen=True)
class JournalPage:
    """One page of the selected events.

    Attributes:
        pin_changes: The pins that changed level.
        next_event_seq: Where the next page begins; a page can be empty
            while more events follow.
        sim_now_us: How far the recording had got when the page was cut.
        lost: The events of the stretch nobody can read any more.
        epoch_changed: Whether the recording was cleared meanwhile.
    """

    pin_changes: tuple[PinChange, ...] = ()
    next_event_seq: int = 0
    sim_now_us: int = 0
    lost: EventLoss = field(default_factory=EventLoss)
    epoch_changed: bool = False
