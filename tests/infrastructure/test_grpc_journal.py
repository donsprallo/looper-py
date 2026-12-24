"""One kind of event of the stream through the gRPC adapter: the filter sent, the page read."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import FirmwareCall, PinChange
from looper.domain.model.journal import JournalSelection
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector


class JournalServicer(service.InspectorServicer):  # type: ignore[misc]
    """Answers one page and keeps what it was asked."""

    def __init__(self) -> None:
        self.asked: list[contract.ReadEventsRequest] = []
        self.batch = contract.EventBatch()

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        self.asked.append(request)
        return self.batch


@pytest.fixture
def served() -> Iterator[tuple[JournalServicer, GrpcInspector]]:
    servicer = JournalServicer()
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    inspector = GrpcInspector(f"127.0.0.1:{port}")
    yield servicer, inspector
    inspector.close()
    server.stop(None)


def test_the_first_page_begins_at_a_time_and_the_next_at_a_number(
    served: tuple[JournalServicer, GrpcInspector],
) -> None:
    servicer, inspector = served
    selection = JournalSelection("pins", since_us=100, until_us=900, pin_ids=(3,))

    inspector.read_journal(2, selection)
    inspector.read_journal(2, selection, 41)

    first, second = servicer.asked
    assert (first.epoch, first.from_us, first.to_us) == (2, 100, 901)
    assert list(first.filter.kinds) == [contract.EVENT_KIND_PIN]
    assert list(first.filter.pin_ids) == [3]
    assert (second.HasField("from_us"), second.from_event_seq, second.to_us) == (False, 41, 901)


def test_a_page_carries_the_edges_and_where_it_stands(
    served: tuple[JournalServicer, GrpcInspector],
) -> None:
    servicer, inspector = served
    pin = contract.PinChange(pin_id=3, high=True, source=contract.SOURCE_FIRMWARE)
    servicer.batch = contract.EventBatch(
        events=[contract.Event(event_seq=7, sim_us=120, pin=pin)],
        next_event_seq=9,
        sim_now_us=800,
        lost=[
            contract.Lost(from_event_seq=1, to_event_seq=4, reason=contract.LOSS_REASON_RETENTION)
        ],
    )

    page = inspector.read_journal(1, JournalSelection("pins", until_us=800))

    assert page.pin_changes == (
        PinChange(pin_id=3, sim_us=120, high=True, source="firmware", event_seq=7),
    )
    assert (page.next_event_seq, page.sim_now_us, page.lost.by_retention) == (9, 800, 4)


def test_calls_are_asked_for_by_function_and_carry_their_line(
    served: tuple[JournalServicer, GrpcInspector],
) -> None:
    servicer, inspector = served
    call = contract.Call(function="gpio_set", peripheral="gpio", call_site=0x401000)
    servicer.batch = contract.EventBatch(
        events=[contract.Event(event_seq=2, sim_us=5, call=call)], next_event_seq=3
    )

    page = inspector.read_journal(1, JournalSelection("calls", functions=("gpio_set",)))

    (asked,) = servicer.asked
    assert list(asked.filter.kinds) == [contract.EVENT_KIND_CALL]
    assert list(asked.filter.call_functions) == ["gpio_set"]
    assert page.calls == (FirmwareCall("gpio_set", "gpio", 5, 0x401000, 2),)
