"""Reading a recording from event number 0 when its numbers begin later (looper-py#20).

The simulation's event numbers go on across a clear and a restart, so a
recording may begin at 70. A server asked for number 0 then names everything
before the recording among what it no longer keeps; asked for simulated time
0 it names only what it let go of from this recording. The stand-in answers
as looper-srv does for a log that begins at `begins` and still keeps `oldest`.
"""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper.domain.model.event_loss import EventLoss
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector


class RecordingServicer(service.InspectorServicer):  # type: ignore[misc]
    """Serves one event, `oldest`, of a recording that began at `begins`."""

    def __init__(self) -> None:
        self.mode = contract.SERVER_MODE_SIMULATION
        self.begins = 70
        self.oldest = 70
        self.reads = 0

    def Describe(self, request: Any, context: Any) -> contract.Description:
        return contract.Description(mode=self.mode)

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        self.reads += 1
        asked = self._number_at_0_s() if request.HasField("from_us") else request.from_event_seq
        sample = contract.Event(event_seq=self.oldest, sample=contract.Sample(channel_id=1))
        return contract.EventBatch(
            epoch=2,
            events=[sample],
            lost=self._let_go_from(asked),
            next_event_seq=self.oldest + 1,
        )

    def _let_go_from(self, asked: int) -> list[contract.Lost]:
        if asked >= self.oldest:
            return []
        reason = contract.LOSS_REASON_RETENTION
        return [contract.Lost(from_event_seq=asked, to_event_seq=self.oldest - 1, reason=reason)]

    def _number_at_0_s(self) -> int:
        """A board's log answers with its oldest event, a simulation's with the first one ever."""
        return self.oldest if self.mode == contract.SERVER_MODE_HARDWARE else self.begins


@pytest.fixture
def servicer() -> RecordingServicer:
    return RecordingServicer()


@pytest.fixture
def inspector(servicer: RecordingServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the stand-in on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_what_was_before_the_recording_is_not_lost_from_it(inspector: GrpcInspector) -> None:
    page = inspector.read_events(2, 0)

    assert page.lost == EventLoss()
    assert [one.event_seq for one in page.samples] == [70]
    assert page.next_event_seq == 71


def test_what_the_server_let_go_of_from_the_recording_is_still_lost(
    inspector: GrpcInspector, servicer: RecordingServicer
) -> None:
    servicer.oldest = 75

    assert inspector.read_events(2, 0).lost == EventLoss(by_retention=5)


def test_a_number_the_caller_names_is_lost_when_it_is_no_longer_there(
    inspector: GrpcInspector, servicer: RecordingServicer
) -> None:
    assert inspector.read_events(2, 60).lost == EventLoss(by_retention=10)
    assert servicer.reads == 1


def test_a_board_s_log_does_not_tell_the_two_apart_so_its_word_stands(
    inspector: GrpcInspector, servicer: RecordingServicer
) -> None:
    servicer.mode = contract.SERVER_MODE_HARDWARE
    inspector.describe()

    assert inspector.read_events(2, 0).lost == EventLoss(by_retention=70)


def test_a_recording_that_begins_at_0_is_asked_for_once(
    inspector: GrpcInspector, servicer: RecordingServicer
) -> None:
    servicer.begins = servicer.oldest = 0

    assert inspector.read_events(1, 0).lost == EventLoss()
    assert servicer.reads == 1
