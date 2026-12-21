"""Reading the recorded event stream from an event number on.

The window reader next door cuts the stream by simulated time, because an
expectation is about a stretch of the run. This is the other way of asking:
a test that has already let time pass wants to walk the traffic itself --
every exchange on the buses, in the order the simulation recorded them.

Where to go on is an event number. The server keeps counting them across a
clear, so a test can hold on to the last one it saw and ask again later.
The epoch is read here rather than asked of the caller: a test counts
events, not recordings.
"""

from __future__ import annotations

import time
import warnings
from collections.abc import Iterator

from looper.application.arguments import whole_number
from looper.application.event_window import DEADLINE_SECONDS, POLL_SECONDS
from looper.application.ports import Inspector, SimulationRefusedError, SimulationUnreachableError
from looper.domain.model import EventPage, Exchange, GraphSwitchMark
from looper.domain.model.switching_marks import SwitchingMark


class EventStream:
    """The recorded events, read page by page from an event number on."""

    def __init__(self, inspector: Inspector) -> None:
        self._inspector = inspector

    def read(self, since: int = 0) -> EventPage:
        """One page of the stream, from event number `since` on.

        The page says where the next one begins (`next_event_seq`); it may
        be empty while more events follow, so that is what a caller goes on
        and never the length of the page.

        Raises:
            SimulationRefusedError: If another client cleared the recording.
        """
        whole_number("since", since)
        return self._page(self._inspector.run_state().epoch, since)

    def exchanges(self, since: int = 0) -> Iterator[Exchange]:
        """Every recorded exchange from event number `since` on, oldest first.

        Reads page after page and ends once the stream has been read to its
        present end. On a clock that runs by itself the end moves, so what
        is yielded is the traffic up to the moment the reading caught up.

        Raises:
            SimulationRefusedError: If another client cleared the recording.
        """
        for page in self._pages(since):
            yield from page.exchanges

    def exchanges_until(self, since: int, now_us: int) -> Iterator[Exchange]:
        """Every recorded exchange from event number `since` on, once the log reached `now_us`.

        The server empties the simulation's rings into its log a moment
        after a run returned -- on a bench, each server from its own device
        -- so a reading right after `advance` may find the log behind the
        clock. This one reads on until the log stands at `now_us`, the time
        the clock stood at when it was asked.

        Raises:
            SimulationRefusedError: If another client cleared the recording.
            SimulationUnreachableError: If the log does not get there in time.
        """
        give_up_at = time.monotonic() + DEADLINE_SECONDS
        whole_number("since", since)
        epoch = self._inspector.run_state().epoch
        reached = since
        while True:
            page = self._page(epoch, reached)
            yield from page.exchanges
            if page.next_event_seq > reached:
                reached = page.next_event_seq
                continue
            if page.sim_now_us >= now_us:
                return
            _wait_for_the_log(give_up_at)

    def graph_switches(self, since: int = 0) -> Iterator[GraphSwitchMark]:
        """Every recorded switch of a group or a block of the graph from event number `since` on.

        Raises:
            SimulationRefusedError: If another client cleared the recording.
        """
        for page in self._pages(since):
            yield from page.graph_switches

    def switching_marks(self, since: int = 0) -> Iterator[SwitchingMark]:
        """Every recorded switching event from event number `since` on (stage D).

        Raises:
            SimulationRefusedError: If another client cleared the recording.
        """
        for page in self._pages(since):
            yield from page.switching_marks

    def _pages(self, since: int) -> Iterator[EventPage]:
        """Page after page, until the stream has been read to its present end."""
        whole_number("since", since)
        epoch = self._inspector.run_state().epoch
        reached = since
        while True:
            page = self._page(epoch, reached)
            yield page
            if page.next_event_seq <= reached:
                return
            reached = page.next_event_seq

    def _page(self, epoch: int, since: int) -> EventPage:
        """One page, with a clear by another client turned into a refusal."""
        page = self._inspector.read_events(epoch, since)
        if page.epoch_changed:
            raise SimulationRefusedError(
                "the recording was cleared while it was being read; "
                "read again to start from the new recording"
            )
        _warn_once_if_lost(page)
        return page


_lost_warned = False


def _warn_once_if_lost(page: EventPage) -> None:
    """Say, once per process, that a page reported lost events.

    A reading loop that never looks at `EventPage.lost` otherwise sees a
    stream with holes in it and nothing to say so.
    """
    global _lost_warned  # noqa: PLW0603 -- one warning per process is the point
    if _lost_warned or page.lost.total == 0:
        return
    _lost_warned = True
    warnings.warn(
        f"the event stream lost events before this client got them{page.lost.note()}; "
        "EventPage.lost counts them, by where they were lost",
        RuntimeWarning,
        stacklevel=2,
    )


def _wait_for_the_log(give_up_at: float) -> None:
    """Pause before asking again, or give up when the log is stuck."""
    if time.monotonic() > give_up_at:
        raise SimulationUnreachableError("the server's event log did not catch up with its clock")
    time.sleep(POLL_SECONDS)
