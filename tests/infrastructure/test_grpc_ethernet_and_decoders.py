"""Ethernet frames and bus decoders through the gRPC adapter (looper-srv#41, #42)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import BusSignal, DecoderState, SimulationRefusedError
from looper.domain.model.bus_decoders import DecoderRequest
from looper.domain.model.ethernet import EthernetHead, EthernetLoss
from looper.domain.model.journal import JournalSelection
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.ethernet_translation import LOSSES
from looper.infrastructure.grpc_inspector import GrpcInspector

NODE, CLIENT = bytes.fromhex("020000000010"), bytes.fromhex("020000000099")


class Servicer(service.InspectorServicer):  # type: ignore[misc]
    """One Ethernet bus, one decoded signal, and a decoder that is not there."""

    def __init__(self) -> None:
        self.asked: list[Any] = []

    def ObserveBuses(self, request: Any, context: Any) -> contract.BusList:
        names = [contract.AddressName(value=0x99FE, text="TECMP")]
        bus = contract.BusView(
            bus_id=1,
            kind="ethernet",
            name="ETH0",
            accepts_ethernet_frames=True,
            address_names=names,
            link_up=False,
            link_text="The link of ETH0 is down.",
        )
        spi = contract.BusView(
            bus_id=2,
            kind="spi",
            name="SPI1",
            messages_unavailable_text="It is the master",
        )
        return contract.BusList(buses=[bus, spi])

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        self.asked.append(request)
        detail = contract.EthernetDetail(
            destination=NODE,
            source=CLIENT,
            ethertype=0x99FE,
            vlan=0,
            data_offset=18,
            destination_text="multicast",
            loss=contract.ETHERNET_LOSS_BUFFER_TOO_SHORT,
        )
        exchange = contract.Exchange(
            bus_id=1, address_value=0x99FE, payload=bytes(64), payload_length=90, ethernet=detail
        )
        return contract.EventBatch(events=[contract.Event(exchange=exchange)])

    def SendBusMessage(self, request: Any, context: Any) -> contract.BusMessageReply:
        self.asked.append(request)
        if len(request.message.ethernet_frame) >= 14:
            return contract.BusMessageReply()
        ack = contract.Ack(refusal=contract.REFUSAL_INVALID, refusal_text="A frame has 14 bytes.")
        return contract.BusMessageReply(ack=ack)

    def ObserveChannels(self, request: Any, context: Any) -> contract.ChannelList:
        source = contract.BusSignalSource(
            decoder_id=2, bus_id=3, message_name="Status", signal_name="Mode", address=5, decimals=0
        )
        plain = contract.ChannelView(channel_id=1, name="NTC")
        signal = contract.ChannelView(
            channel_id=9, name="Status.Mode", is_silent=True, bus_signal=source
        )
        return contract.ChannelList(channels=[plain, signal])

    def ListBusDecoders(self, request: Any, context: Any) -> contract.BusDecoderList:
        changed = contract.BusDecoderView(
            decoder_id=2,
            direction=contract.BUS_DECODER_DIRECTION_BOTH,
            state=contract.BUS_DECODER_STATE_FILE_CHANGED,
            channel_ids=[9],
        )
        return contract.BusDecoderList(decoders=[changed, contract.BusDecoderView(decoder_id=3)])

    def AddBusDecoder(self, request: Any, context: Any) -> contract.BusDecoderReply:
        self.asked.append(request)
        view = contract.BusDecoderView(decoder_id=4, text="1 message, 1 signal")
        return contract.BusDecoderReply(accepted=True, decoder=view)

    def RemoveBusDecoder(self, request: Any, context: Any) -> contract.BusDecoderReply:
        return contract.BusDecoderReply(refusal_text=f"There is no decoder {request.decoder_id}.")


@pytest.fixture
def served() -> Iterator[tuple[Servicer, GrpcInspector]]:
    servicer = Servicer()
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    inspector = GrpcInspector(f"127.0.0.1:{port}")
    yield servicer, inspector
    inspector.close()
    server.stop(None)


def test_the_bus_says_what_it_takes_and_names_its_ethertypes(
    served: tuple[Servicer, GrpcInspector],
) -> None:
    bus, _ = served[1].read_buses()

    assert (bus.kind, bus.accepts_ethernet_frames) == ("ethernet", True)
    assert bus.address_names == ((0x99FE, "TECMP"),)


def test_a_bus_says_how_its_link_stands_and_why_it_takes_no_message(
    served: tuple[Servicer, GrpcInspector],
) -> None:
    ethernet, spi = served[1].read_buses()

    assert (ethernet.link_up, ethernet.link_text) == (False, "The link of ETH0 is down.")
    # A bus without a link is not one whose link is down.
    assert (spi.link_up, spi.link_text) == (None, "")
    assert spi.messages_unavailable_text == "It is the master"


def test_every_loss_of_the_contract_has_a_name() -> None:
    named = {number for number in contract.EthernetLoss.values() if number}

    assert set(LOSSES) == named


def test_frames_are_asked_for_by_bus_and_ethertype(
    served: tuple[Servicer, GrpcInspector],
) -> None:
    servicer, inspector = served

    page = inspector.read_journal(
        1, JournalSelection("frames", bus_ids=(1,), bus_addresses=(0x99FE,))
    )

    asked = servicer.asked[0].filter
    assert (list(asked.kinds), list(asked.bus_ids)) == ([contract.EVENT_KIND_EXCHANGE], [1])
    assert list(asked.bus_addresses) == [0x99FE]
    (frame,) = page.frames
    # A priority tag is a tag: VLAN 0 is not the same as none.
    assert frame.ethernet == EthernetHead(
        NODE, CLIENT, 0x99FE, 0, 18, "multicast", EthernetLoss.BUFFER_TOO_SHORT
    )
    assert (len(frame.payload), frame.length) == (64, 90)


def test_a_frame_is_sent_whole_or_refused_in_the_server_s_words(
    served: tuple[Servicer, GrpcInspector],
) -> None:
    servicer, inspector = served

    inspector.send_ethernet_frame(1, bytes(60))

    sent = servicer.asked[0].message
    assert (sent.bus_id, sent.ethernet_frame, sent.payload) == (1, bytes(60), b"")
    with pytest.raises(SimulationRefusedError, match="A frame has 14 bytes"):
        inspector.send_ethernet_frame(1, b"short")


def test_a_decoded_channel_says_which_signal_it_is(served: tuple[Servicer, GrpcInspector]) -> None:
    plain, signal = served[1].read_channels()

    assert (plain.bus_signal, plain.is_silent) == (None, False)
    assert signal.is_silent
    # 0 digits is an answer; no range is none.
    assert signal.bus_signal == BusSignal(2, 3, "Status", "Mode", 5, decimals=0)


def test_the_decoders_say_how_they_are_doing(served: tuple[Servicer, GrpcInspector]) -> None:
    changed, old_server = served[1].list_bus_decoders()

    assert (changed.state, changed.direction, changed.channel_ids) == (
        DecoderState.FILE_CHANGED,
        None,
        (9,),
    )
    assert (old_server.state, old_server.direction) == (DecoderState.UNKNOWN, "outbound")


def test_a_decoder_takes_the_place_of_another(served: tuple[Servicer, GrpcInspector]) -> None:
    servicer, inspector = served
    request = DecoderRequest(3, "a.dbc", "hv", ("Status",), "inbound", replaces_decoder_id=2)

    added = inspector.add_bus_decoder(request)

    (asked,) = servicer.asked
    assert (asked.bus_id, asked.path, asked.prefix) == (3, "a.dbc", "hv")
    assert asked.direction == contract.BUS_DECODER_DIRECTION_RECEIVED
    assert (list(asked.messages), asked.replaces_decoder_id) == (["Status"], 2)
    assert (added.decoder_id, added.text) == (4, "1 message, 1 signal")


def test_a_decoder_that_is_not_there_cannot_be_removed(
    served: tuple[Servicer, GrpcInspector],
) -> None:
    with pytest.raises(SimulationRefusedError, match=r"There is no decoder 7\."):
        served[1].remove_bus_decoder(7)
