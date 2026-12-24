"""One kind of event of the stream over gRPC, mixed into `GrpcInspector`."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.journal_port import JournalInspector
from looper.domain.model.journal import JournalPage, JournalSelection
from looper.infrastructure import journal_translation as translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcJournalCalls(JournalInspector):
    """``ReadEvents`` with a filter, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def read_journal(
        self, epoch: int, selection: JournalSelection, from_event_seq: int | None = None
    ) -> JournalPage:
        """One page of the selected events, from the selection's time or an event number on."""
        request = contract.ReadEventsRequest(
            epoch=epoch, filter=translation.filter_of(selection), to_us=selection.until_us + 1
        )
        if from_event_seq is None:
            request.from_us = selection.since_us
        else:
            request.from_event_seq = from_event_seq
        return translation.page_of(self._call(self._stub.ReadEvents, request))
