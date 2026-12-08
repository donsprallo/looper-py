"""Call sites on the stream and their lines through the gRPC adapter (looper-srv#15)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import CallSite, SimulationRefusedError
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

LED_TOGGLE = contract.CallSite(
    call_site=0x0800_1234,
    path="/work/blinky/src/app.c",
    line=73,
    function="led_toggle",
    place_text="app.c:73 in led_toggle()",
)


class CallSiteServicer(service.InspectorServicer):  # type: ignore[misc]
    """Streams a firmware and a client pin change and an exchange, and names one call site."""

    def __init__(self) -> None:
        self.asked: list[Any] = []
        self.simulating = True

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        self.asked.append(request)
        firmware = contract.PinChange(pin_id=4, high=True, call_site=LED_TOGGLE.call_site)
        client = contract.PinChange(pin_id=5, high=False, source=contract.SOURCE_CLIENT)
        exchange = contract.Exchange(bus_id=2, call_site=0x0800_2000)
        return contract.EventBatch(
            events=[
                contract.Event(event_seq=7, sim_us=1_000, pin=firmware),
                contract.Event(event_seq=8, sim_us=2_000, pin=client),
                contract.Event(event_seq=9, sim_us=3_000, exchange=exchange),
            ]
        )

    def ResolveCallSites(self, request: Any, context: Any) -> contract.CallSiteList:
        self.asked.append(request)
        if not self.simulating:
            context.abort(grpc.StatusCode.FAILED_PRECONDITION, "There is no simulation to ask.")
        known = [LED_TOGGLE] if LED_TOGGLE.call_site in request.call_sites else []
        return contract.CallSiteList(sites=known)


@pytest.fixture
def servicer() -> CallSiteServicer:
    return CallSiteServicer()


@pytest.fixture
def inspector(servicer: CallSiteServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_the_stream_is_asked_for_pin_changes(
    inspector: GrpcInspector, servicer: CallSiteServicer
) -> None:
    inspector.read_events(epoch=1, from_event_seq=0)

    assert contract.EVENT_KIND_PIN in servicer.asked[0].filter.kinds


def test_a_pin_change_comes_with_its_source_and_call_site(inspector: GrpcInspector) -> None:
    firmware, client = inspector.read_events(epoch=1, from_event_seq=0).pin_changes

    assert (firmware.pin_id, firmware.sim_us, firmware.high) == (4, 1_000, True)
    assert (firmware.source, firmware.call_site, firmware.event_seq) == ("firmware", 0x08001234, 7)
    assert firmware.by_firmware
    assert (client.source, client.call_site, client.by_firmware) == ("client", 0, False)


def test_an_exchange_comes_with_its_call_site(inspector: GrpcInspector) -> None:
    (exchange,) = inspector.read_events(epoch=1, from_event_seq=0).exchanges

    assert exchange.call_site == 0x0800_2000


def test_the_server_names_the_line_of_a_call_site(
    inspector: GrpcInspector, servicer: CallSiteServicer
) -> None:
    sites = inspector.resolve_call_sites([LED_TOGGLE.call_site, 0x0800_2000])

    assert sites == (
        CallSite(
            0x0800_1234, "/work/blinky/src/app.c", 73, "led_toggle", "app.c:73 in led_toggle()"
        ),
    )
    assert list(servicer.asked[0].call_sites) == [0x0800_1234, 0x0800_2000]


def test_naming_lines_without_a_simulation_is_a_refusal_with_its_sentence(
    inspector: GrpcInspector, servicer: CallSiteServicer
) -> None:
    servicer.simulating = False

    with pytest.raises(SimulationRefusedError, match="no simulation to ask"):
        inspector.resolve_call_sites([LED_TOGGLE.call_site])
