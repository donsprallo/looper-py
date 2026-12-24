"""Reading the event stream over gRPC, and what a recording lost.

Kept apart from the other calls for the one rule it holds: event number 0
asks for the whole recording, and what was recorded before the recording
began is not lost from it (`GrpcEventCalls.read_events`).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from typing import Any

from looper.domain.model import EventPage
from looper.infrastructure import translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

#: The kinds of event a test looks at; the stream also carries calls, applied
#: commands and more. A PWM's changes say when it got to a duty, a switch of
#: the graph when a group or a block went on or off; on a board, RTT carries
#: the firmware's output and the input written to it.
EVENT_KINDS = [
    contract.EVENT_KIND_SAMPLE,
    contract.EVENT_KIND_PIN,
    contract.EVENT_KIND_EXCHANGE,
    contract.EVENT_KIND_RESET,
    contract.EVENT_KIND_FLASH,
    contract.EVENT_KIND_INTERRUPT,
    contract.EVENT_KIND_PWM,
    contract.EVENT_KIND_GRAPH_SWITCH,
    contract.EVENT_KIND_RTT,
    contract.EVENT_KIND_SWITCHING,
]


class GrpcEventCalls:
    """The event stream part of the port, over the stub `GrpcInspector` holds."""

    _stub: service.InspectorStub
    #: Whether the server serves a board, as `describe` learned.
    _serves_a_board = False

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def read_events(self, epoch: int, from_event_seq: int) -> EventPage:
        """One page of samples, pin changes and exchanges, from an event number on.

        The numbers go on across a clear and a restart, so a recording may
        begin at 70. Asked for number 0, the server then counts everything
        before the recording as no longer kept; asked for simulated time 0,
        it counts only what it let go of from this recording. That is the
        count a page from number 0 carries. A number above 0 is the
        caller's own, and what is missing from it on is lost to the caller.
        """
        page = self._events_page(epoch, contract.ReadEventsRequest(from_event_seq=from_event_seq))
        if from_event_seq > 0 or page.lost.by_retention == 0 or self._serves_a_board:
            # A board's log answers time 0 with its oldest event and says of no loss.
            return page
        first = contract.ReadEventsRequest(from_us=0, max_events=1)
        beginning = self._events_page(epoch, first)
        if beginning.epoch_changed:
            return page
        return replace(page, lost=replace(page.lost, by_retention=beginning.lost.by_retention))

    def _events_page(self, epoch: int, request: contract.ReadEventsRequest) -> EventPage:
        """The page `request` asks for, of this recording and of the kinds the library reads."""
        request.epoch = epoch
        request.filter.CopyFrom(contract.EventFilter(kinds=EVENT_KINDS))
        return translation.event_page_of(self._call(self._stub.ReadEvents, request))
