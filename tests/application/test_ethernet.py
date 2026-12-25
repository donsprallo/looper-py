"""A simulation's Ethernet bus through the port (looper-srv#41)."""

from __future__ import annotations

from dataclasses import replace

import pytest

from doubles import ScriptedInspector
from looper import Bus, EthernetFrame, Exchange, Simulation, SimulationRefusedError, mac_address
from looper.domain.model.ethernet import EthernetHead, EthernetLoss

NODE = mac_address("02:00:00:00:00:10")
CLIENT = mac_address("02:00:00:00:00:99")
ETH0 = Bus(1, "ethernet", "ETH0", accepts_ethernet_frames=True)
ETH1 = Bus(2, "ethernet", "ETH1", accepts_ethernet_frames=True)
CAN1 = Bus(3, "can", "CAN1", accepts_messages=True)
TECMP, ARP = 0x99FE, 0x0806


def exchange(number: int, bus_id: int, ethertype: int, vlan: int | None = None) -> Exchange:
    raw = EthernetFrame(NODE, CLIENT, ethertype, bytes([number]) * 50, vlan).raw
    return Exchange(
        bus_id=bus_id,
        sim_us=100 * number,
        address=ethertype,
        display_address=f"0x{ethertype:X}",
        direction="outbound",
        payload=raw[:64],
        response=b"",
        length=len(raw),
        accepted=True,
        event_seq=number,
        ethernet=EthernetHead(NODE, CLIENT, ethertype, vlan),
    )


@pytest.fixture
def inspector() -> ScriptedInspector:
    """A firmware with one Ethernet bus and a CAN bus."""
    scripted = ScriptedInspector()
    scripted.buses = (CAN1, ETH0)
    scripted.recorded = (
        exchange(0, 1, TECMP),
        exchange(1, 1, ARP),
        exchange(2, 2, TECMP),
        exchange(3, 1, TECMP, vlan=5),
    )
    scripted.run = replace(scripted.run, now_us=500)
    scripted.journal_now_us = 500
    return scripted


def test_the_frames_of_one_ethertype_are_picked_out_by_the_server(
    inspector: ScriptedInspector,
) -> None:
    plain, tagged = Simulation(inspector).ethernet.frames(ethertype=TECMP)

    assert (plain.sim_us, plain.source, plain.destination, plain.vlan) == (0, CLIENT, NODE, None)
    assert (plain.payload, plain.length, plain.is_cut) == (bytes(50), 64, False)
    assert (tagged.vlan, tagged.payload, tagged.length) == (5, b"\x03" * 46, 68)
    assert tagged.is_cut
    (asked,) = inspector.journal_asks
    assert (asked.bus_ids, asked.bus_addresses, asked.until_us) == ((1,), (TECMP,), 500)


def test_every_frame_since_a_moment(inspector: ScriptedInspector) -> None:
    frames = Simulation(inspector).ethernet.frames(since_us=100)

    assert [frame.ethertype for frame in frames] == [ARP, TECMP]


def test_a_frame_is_sent_as_it_is_written(inspector: ScriptedInspector) -> None:
    ethernet = Simulation(inspector).ethernet
    frame = EthernetFrame(NODE, CLIENT, ARP, b"who?")

    ethernet.inject(frame)
    ethernet.inject(frame.raw)

    assert inspector.frames_sent == [(1, frame.raw), (1, frame.raw)]


def test_one_of_several_buses_has_to_be_named(inspector: ScriptedInspector) -> None:
    inspector.buses = (ETH1, ETH0)
    simulation = Simulation(inspector)

    with pytest.raises(SimulationRefusedError, match="several Ethernet buses, ETH0, ETH1"):
        simulation.ethernet.frames()

    assert simulation.ethernet.on("ETH1").bus == ETH1
    assert len(simulation.ethernet.on("ETH1").frames()) == 1


def test_what_is_no_ethernet_bus_is_refused(inspector: ScriptedInspector) -> None:
    simulation = Simulation(inspector)
    with pytest.raises(SimulationRefusedError, match="CAN1 is no Ethernet bus"):
        simulation.expect().ethernet("CAN1")

    inspector.buses = (CAN1,)
    with pytest.raises(SimulationRefusedError, match="registered no Ethernet bus"):
        simulation.expect().ethernet()


def test_an_expectation_of_frames_is_checked_in_its_window(inspector: ScriptedInspector) -> None:
    inspector.exchanges = (exchange(0, 1, TECMP),)
    check = Simulation(inspector).expect()

    check.ethernet().carried(ethertype=TECMP, at_least=1).ethernet().never_carried(ARP)
    check.ethernet().nothing_refused()

    report = check.evaluate(for_seconds=0.001)
    assert report, report.summary


def test_a_lost_frame_says_why_and_one_for_everybody_says_so(inspector: ScriptedInspector) -> None:
    head = EthernetHead(
        b"\xff" * 6,
        CLIENT,
        ARP,
        data_offset=14,
        destination_text="broadcast",
        loss=EthernetLoss.QUEUE_FULL,
    )
    lost = replace(exchange(1, 1, ARP), accepted=False, refused_text="It was full.", ethernet=head)
    inspector.recorded = (lost,)

    (frame,) = Simulation(inspector).ethernet.frames(ARP)

    assert (frame.accepted, frame.loss, frame.refused_text) == (
        False,
        EthernetLoss.QUEUE_FULL,
        "It was full.",
    )
    assert (frame.destination_text, frame.data_offset) == ("broadcast", 14)
