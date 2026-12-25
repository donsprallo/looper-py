"""Breakouts through the gRPC adapter, against a scripted server."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import (
    BoardNodeKind,
    BreakoutKind,
    BreakoutOrigin,
    BreakoutOverflow,
    BreakoutProtocol,
    ProFeatureLockedError,
    SimulationRefusedError,
)
from looper.domain.model.breakouts import BreakoutRequest
from looper.infrastructure import breakout_translation, translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

AGAIN = "UART1 port 1 is on the host as 127.0.0.1:27000 already. One breakout per UART port."
REAL_PORT = "A real COM port is part of looper Pro - this is the free download."
NOTICE = "UART1 port 1 is on the host as 127.0.0.1:27000. Connect a raw TCP client to it."
VIEW = contract.BreakoutView(
    breakout_id=1,
    bus_id=3,
    bus_label="UART1",
    uart_port=1,
    bus_kind="uart",
    kind=contract.BREAKOUT_KIND_TCP,
    origin=contract.BREAKOUT_ORIGIN_LOOPER_TOML,
    where_text="127.0.0.1:27000",
    state_text="waiting for a client",
    number=27000,
    unit="B",
    closable=True,
)


class BreakoutServicer(service.InspectorServicer):  # type: ignore[misc]
    """Opens one TCP breakout, refuses a second, and locks a real COM port."""

    def __init__(self) -> None:
        self.requests: list[contract.BreakoutRequest] = []

    def DescribeBreakoutKinds(self, request: Any, context: Any) -> contract.BreakoutKinds:
        option = contract.BreakoutKindOption(
            kind=contract.BREAKOUT_KIND_SOCKETCAND,
            name_text="socketcand",
            available=True,
            overflows=[contract.BREAKOUT_OVERFLOW_HOLD],
            number_text="29536",
        )
        port = contract.HostPort(kind=contract.BREAKOUT_KIND_COM, name="COM5", partner="COM6")
        return contract.BreakoutKinds(
            bus_id=request.bus_id, bus_label="CAN1", kinds=[option], ports=[port]
        )

    def ObserveBreakouts(self, request: Any, context: Any) -> contract.BreakoutsState:
        return contract.BreakoutsState(revision=4, breakouts=[VIEW])

    def OpenBreakout(self, request: Any, context: Any) -> contract.BreakoutReply:
        self.requests.append(request)
        if request.kind == contract.BREAKOUT_KIND_COM:
            context.abort(grpc.StatusCode.PERMISSION_DENIED, REAL_PORT)
        if len(self.requests) > 1:
            refusal = contract.Ack(refusal=contract.REFUSAL_NOT_ACCEPTED, refusal_text=AGAIN)
            return contract.BreakoutReply(ack=refusal)
        return contract.BreakoutReply(breakout=VIEW, notice_text=NOTICE)

    def CloseBreakout(self, request: Any, context: Any) -> contract.BreakoutReply:
        return contract.BreakoutReply(notice_text=f"Closed breakout {request.breakout_id}.")

    def ObserveRun(self, request: Any, context: Any) -> contract.RunState:
        return contract.RunState(open_breakouts=2, breakout_traffic_text="⇱ 2")

    def DescribeBoard(self, request: Any, context: Any) -> contract.BoardView:
        host = contract.BoardNode(key="host:1", kind=contract.BoardNode.HOST, title="COM6")
        rail = contract.BoardNode(
            key="bus:UART1", kind=contract.BoardNode.BUS, breakout_text="on the host as COM6"
        )
        return contract.BoardView(nodes=[rail, host])


@pytest.fixture
def servicer() -> BreakoutServicer:
    return BreakoutServicer()


@pytest.fixture
def inspector(servicer: BreakoutServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_the_kinds_name_their_enums_as_the_domain_does(inspector: GrpcInspector) -> None:
    kinds = inspector.read_breakout_kinds(2, 0)

    assert kinds.kind("socketcand").overflows == (BreakoutOverflow.HOLD,)
    assert (kinds.ports[0].kind, kinds.ports[0].partner) == (BreakoutKind.COM, "COM6")


def test_an_opened_breakout_carries_the_notice_and_the_request_went_out_whole(
    inspector: GrpcInspector, servicer: BreakoutServicer
) -> None:
    request = BreakoutRequest(bus_id=3, kind=BreakoutKind.TCP, uart_port=1, number=27000)

    opened = inspector.open_breakout(request)

    sent = servicer.requests[0]
    assert (sent.bus_id, sent.uart_port, sent.kind, sent.number) == (
        3,
        1,
        contract.BREAKOUT_KIND_TCP,
        27000,
    )
    assert (opened.where_text, opened.number, opened.notice_text) == (
        "127.0.0.1:27000",
        27000,
        NOTICE,
    )
    assert opened.origin is BreakoutOrigin.LOOPER_TOML


def test_a_refused_ack_is_raised_with_the_sentence(inspector: GrpcInspector) -> None:
    request = BreakoutRequest(bus_id=3, kind=BreakoutKind.TCP, uart_port=1)
    inspector.open_breakout(request)

    with pytest.raises(SimulationRefusedError) as refused:
        inspector.open_breakout(request)
    assert str(refused.value) == AGAIN


def test_a_real_com_port_in_the_free_download_is_locked(inspector: GrpcInspector) -> None:
    with pytest.raises(ProFeatureLockedError) as locked:
        inspector.open_breakout(BreakoutRequest(bus_id=3, kind=BreakoutKind.COM, port="COM3"))
    assert str(locked.value) == REAL_PORT


def test_the_listing_the_notice_of_a_close_and_the_run_s_texts(inspector: GrpcInspector) -> None:
    listing = inspector.read_breakouts()

    assert (listing.revision, listing.on("UART1", 1).state_text) == (4, "waiting for a client")
    assert inspector.close_breakout(1) == "Closed breakout 1."
    run = inspector.run_state()
    assert (run.breakouts.open_breakouts, run.breakouts.traffic_text) == (2, "⇱ 2")


def test_the_board_draws_the_host_and_the_rail_s_caption(inspector: GrpcInspector) -> None:
    board = inspector.read_board()

    assert board.nodes[1].kind is BoardNodeKind.HOST
    assert board.nodes[0].breakout_text == "on the host as COM6"


def test_an_exchange_from_the_host_is_marked_and_keeps_its_sentence() -> None:
    exchange = contract.Exchange(
        bus_id=3, source=contract.SOURCE_HOST, sender_text="host", host_text="From the host."
    )
    batch = contract.EventBatch(events=[contract.Event(event_seq=1, exchange=exchange)])

    read = translation.event_page_of(batch).exchanges[0]

    assert (read.from_host, read.sender_text, read.host_text) == (True, "host", "From the host.")


def test_slcan_goes_out_as_the_contract_s_protocol(
    inspector: GrpcInspector, servicer: BreakoutServicer
) -> None:
    request = BreakoutRequest(bus_id=2, kind=BreakoutKind.TCP, protocol=BreakoutProtocol.SLCAN)

    opened = inspector.open_breakout(request)

    assert servicer.requests[0].protocol == contract.BREAKOUT_PROTOCOL_SLCAN
    assert (opened.protocol, opened.listen_only) == (BreakoutProtocol.RAW, False)


def test_a_breakout_on_a_bench_names_the_device_that_holds_it() -> None:
    view = contract.BreakoutView(
        breakout_id=3,
        bus_id=2,
        bus_label="CAN1",
        kind=contract.BREAKOUT_KIND_SOCKETCAND,
        hosting_device="thermostat",
        via_text="via thermostat",
    )

    read = breakout_translation.breakout_of(view)

    assert (read.hosting_device, read.via_text) == ("thermostat", "via thermostat")


@pytest.mark.parametrize(
    ("peer", "is_sent"), [(None, False), ("", True), ("127.0.0.1:47000", True)]
)
def test_a_udp_breakout_goes_out_with_its_peer_only_where_one_was_said(
    inspector: GrpcInspector, servicer: BreakoutServicer, peer: str | None, is_sent: bool
) -> None:
    inspector.open_breakout(BreakoutRequest(bus_id=1, kind=BreakoutKind.UDP, peer=peer))

    sent = servicer.requests[0]
    assert sent.kind == contract.BREAKOUT_KIND_UDP
    assert (sent.HasField("peer"), sent.peer) == (is_sent, peer or "")


def test_a_udp_breakout_says_where_it_listens_and_what_it_refused() -> None:
    view = contract.BreakoutView(
        breakout_id=1,
        kind=contract.BREAKOUT_KIND_UDP,
        listen_address="127.0.0.1",
        peer="127.0.0.1:47000",
        refused_in=3,
    )

    read = breakout_translation.breakout_of(view)

    assert read.kind is BreakoutKind.UDP
    assert (read.listen_address, read.peer, read.refused_in) == ("127.0.0.1", "127.0.0.1:47000", 3)


def test_every_kind_of_the_contract_has_a_name() -> None:
    numbers = {number for number in contract.BreakoutKind.values() if number}

    assert set(breakout_translation.KIND_VALUES.values()) == numbers
