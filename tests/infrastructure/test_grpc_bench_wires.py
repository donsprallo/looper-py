"""Pin wires of a bench through the gRPC adapter and the translation (bench stage 2, L2-3)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import BoardEdgeKind
from looper.domain.model.bench import JoinKind, JoinPorts
from looper.infrastructure import (
    bench_translation,
    board_translation,
    call_site_translation,
    translation,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

SLOW = "The bench steps every 9 µs while this wire is on: about 111× slower than without it."
FOLLOWS = "gateway's IGN follows thermostat's HEAT_REQ on the bench"


class WireServicer(service.InspectorServicer):  # type: ignore[misc]
    """Lists the gateway with its pins for a wire, and keeps what was asked."""

    def __init__(self) -> None:
        self.asked: list[Any] = []
        self.joined: list[Any] = []

    def DescribeJoinCandidates(self, request: Any, context: Any) -> contract.JoinCandidates:
        self.asked.append(request)
        pins = [
            contract.JoinPinChoice(
                pin_id=3, label="LED", reason_text="an output: a wire ends at an input"
            ),
            contract.JoinPinChoice(pin_id=8, label="IGN", is_input=True, preselected=True),
        ]
        gateway = contract.JoinCandidate(
            instance_id="gw-1", firmware_name="gateway", joinable=True, pins=pins
        )
        return contract.JoinCandidates(title="Wire", candidates=[gateway], speed_text=SLOW)

    def JoinBus(self, request: Any, context: Any) -> contract.BenchState:
        self.joined.append(request)
        return contract.BenchState(revision=2, phase=contract.BENCH_PHASE_JOINING)


@pytest.fixture
def servicer() -> WireServicer:
    return WireServicer()


@pytest.fixture
def inspector(servicer: WireServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_wire_s_candidates_carry_the_peer_s_pins_and_the_price_of_the_delay(
    inspector: GrpcInspector, servicer: WireServicer
) -> None:
    listing = inspector.read_join_candidates(0, JoinPorts(JoinKind.PIN, pin_id=4, delay_us=9))

    asked = servicer.asked[0]
    assert (asked.kind, asked.pin_id, asked.delay_us) == (contract.JOIN_KIND_PIN, 4, 9)
    assert listing.speed_text == SLOW
    ign = listing.running("gateway").pins[1]
    assert (ign.pin_id, ign.label, ign.is_input, ign.preselected, ign.fits) == (
        8,
        "IGN",
        True,
        True,
        True,
    )
    assert listing.running("gateway").pins[0].reason_text.startswith("an output")


def test_a_wire_s_join_names_both_pins_and_the_delay(
    inspector: GrpcInspector, servicer: WireServicer
) -> None:
    inspector.join_bus(0, "gw-1", 0, JoinPorts(JoinKind.PIN, pin_id=4, peer_pin_id=8, delay_us=50))

    joined = servicer.joined[0]
    assert (joined.kind, joined.pin_id, joined.peer_pin_id, joined.delay_us) == (
        contract.JOIN_KIND_PIN,
        4,
        8,
        50,
    )


def test_the_bench_brings_its_wires_with_every_field() -> None:
    wire = contract.BenchPinWire(
        join="HEAT_REQ_IGN",
        from_device="thermostat",
        from_pin_id=4,
        from_pin="HEAT_REQ",
        to_device="gateway",
        to_pin_id=8,
        to_pin="IGN",
        delay_us=50,
        delay_text="+50 µs",
        outgoing=True,
        level_text="high",
        edges=212,
        text="HEAT_REQ → gateway · IGN · +50 µs",
        hover_text="thermostat's HEAT_REQ drives gateway's IGN 50 µs later · 212 edges",
    )

    (read,) = bench_translation.bench_state_of(contract.BenchState(wires=[wire])).wires

    assert (read.join, read.from_device, read.from_pin_id, read.from_pin) == (
        "HEAT_REQ_IGN",
        "thermostat",
        4,
        "HEAT_REQ",
    )
    assert (read.to_device, read.to_pin_id, read.to_pin) == ("gateway", 8, "IGN")
    assert (read.delay_us, read.delay_text, read.outgoing, read.level_text) == (
        50,
        "+50 µs",
        True,
        "high",
    )
    assert (read.edges, read.text) == (212, "HEAT_REQ → gateway · IGN · +50 µs")
    assert read.hover_text.endswith("212 edges")


def test_an_edge_a_wire_drove_names_the_device_that_sent_it() -> None:
    change = contract.PinChange(
        pin_id=8, high=True, source=contract.SOURCE_LINK, sender_device="thermostat"
    )
    batch = contract.EventBatch(events=[contract.Event(event_seq=3, sim_us=150, pin=change)])

    (read,) = call_site_translation.pin_changes_of(batch)

    assert (read.source, read.sender_device, read.sim_us) == ("link", "thermostat", 150)


def test_a_wired_input_says_why_a_test_cannot_drive_it() -> None:
    view = contract.SimulationView(
        pins=[contract.PinView(pin_id=8, name="IGN", level="high", drive_text=FOLLOWS)]
    )

    assert translation.pins_of(view)[0].drive_text == FOLLOWS


def test_the_stub_of_a_wire_at_a_pin_is_a_dashed_edge_of_its_own_kind() -> None:
    edge = contract.BoardEdge(
        from_key="pin:4",
        to_key="peer:gateway:IGN",
        kind=contract.BoardEdge.PIN_TO_PEER,
        text="→ gateway · IGN · +50 µs",
        dashed=True,
    )

    read = board_translation.edge_of(edge)

    assert (read.kind, read.text, read.dashed) == (
        BoardEdgeKind.PIN_TO_PEER,
        "→ gateway · IGN · +50 µs",
        True,
    )
