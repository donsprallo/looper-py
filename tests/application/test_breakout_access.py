"""Breakouts through the port: a bus named by its label, `port` where its kind wants it."""

from __future__ import annotations

import pytest

from breakout_doubles import CAN1_KINDS
from doubles import ScriptedInspector
from looper import (
    Breakout,
    BreakoutKind,
    BreakoutOverflow,
    BreakoutProtocol,
    Breakouts,
    Bus,
    Simulation,
    SimulationRefusedError,
)
from looper.domain.model.breakouts import BreakoutRequest

TERMINAL = (
    "UART1 port 0 has Terminal on it, attached in the board code; "
    "a breakout needs a port of its own."
)


@pytest.fixture
def inspector() -> ScriptedInspector:
    scripted = ScriptedInspector()
    scripted.buses = (Bus(2, "can", "CAN1"), Bus(3, "uart", "UART1"), Bus(4, "ethernet", "ETH0"))
    return scripted


def test_the_kinds_of_a_bus_are_asked_for_by_its_id(inspector: ScriptedInspector) -> None:
    kinds = Simulation(inspector).breakout_kinds("UART1", uart_port=1)

    assert inspector.kinds_asked == [(3, 1)]
    assert kinds == CAN1_KINDS
    assert kinds.kind("socketcand").available


def test_a_tcp_number_is_the_request_s_number(inspector: ScriptedInspector) -> None:
    opened = Simulation(inspector).open_breakout("UART1", as_="tcp", port=27001, uart_port=1)

    assert inspector.breakout_requests == [
        BreakoutRequest(bus_id=3, kind=BreakoutKind.TCP, uart_port=1, number=27001)
    ]
    assert opened.number == 27001


@pytest.mark.parametrize(
    ("kind", "port", "field"),
    [("com", "COM5", "port"), ("pty", "/tmp/ttyBLINKY", "link")],
)
def test_a_name_is_a_com_port_or_a_pty_s_link(
    inspector: ScriptedInspector, kind: str, port: str, field: str
) -> None:
    Simulation(inspector).open_breakout("UART1", as_=kind, port=port, overflow="drop")

    request = inspector.breakout_requests[0]
    assert getattr(request, field) == port
    assert request.overflow == BreakoutOverflow.DROP


def test_a_name_for_a_numbered_kind_is_a_type_error(inspector: ScriptedInspector) -> None:
    with pytest.raises(TypeError, match="TCP number"):
        Simulation(inspector).open_breakout("CAN1", as_="socketcand", port="29536")

    assert inspector.breakout_requests == []


def test_an_unknown_bus_is_refused_with_the_names_there_are(inspector: ScriptedInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="CAN1, ETH0, UART1"):
        Simulation(inspector).open_breakout("UART7", as_="tcp")


def test_the_server_s_refusal_is_raised_with_its_sentence(inspector: ScriptedInspector) -> None:
    inspector.breakout_refusal = TERMINAL

    with pytest.raises(SimulationRefusedError) as refused:
        Simulation(inspector).open_breakout("UART1", as_="tcp")
    assert str(refused.value) == TERMINAL


def test_a_change_keeps_bus_kind_and_what_is_left_out(inspector: ScriptedInspector) -> None:
    simulation = Simulation(inspector)
    opened = simulation.open_breakout("CAN1", as_="socketcand", port=29536)

    simulation.change_breakout(opened.breakout_id, port=29537)

    changed = inspector.breakout_requests[-1]
    assert (changed.breakout_id, changed.bus_id, changed.kind) == (1, 2, BreakoutKind.SOCKETCAND)
    assert (changed.number, changed.overflow) == (29537, BreakoutOverflow.HOLD)


def test_a_change_of_no_breakout_is_refused(inspector: ScriptedInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="no breakout 9"):
        Simulation(inspector).change_breakout(9, overflow="drop")


def test_close_takes_a_view_or_its_id_and_returns_the_notice(inspector: ScriptedInspector) -> None:
    simulation = Simulation(inspector)
    view = Breakout(breakout_id=4, bus_id=3, bus_label="UART1", kind=BreakoutKind.TCP)

    notices = (simulation.close_breakout(view), simulation.close_breakout(5))

    assert inspector.closed_breakouts == [4, 5]
    assert notices[0] == "Closed breakout 4 on the host."


def test_the_listing_finds_a_bus_s_breakout_by_its_label(inspector: ScriptedInspector) -> None:
    uart = Breakout(breakout_id=1, bus_id=3, bus_label="UART1", kind=BreakoutKind.TCP, uart_port=1)
    inspector.breakout_list = Breakouts(revision=2, breakouts=(uart,))

    listing = Simulation(inspector).breakouts()

    assert listing.on("UART1", uart_port=1) == uart
    with pytest.raises(KeyError, match="UART1 has no breakout"):
        listing.on("UART1")


def test_can_over_tcp_asks_for_slcan(inspector: ScriptedInspector) -> None:
    Simulation(inspector).open_breakout("CAN1", as_="tcp", protocol="slcan")

    assert inspector.breakout_requests == [
        BreakoutRequest(bus_id=2, kind=BreakoutKind.TCP, protocol=BreakoutProtocol.SLCAN)
    ]


def test_socketcan_names_its_interface(inspector: ScriptedInspector) -> None:
    Simulation(inspector).open_breakout("CAN1", as_="socketcan", port="vcan0")

    assert inspector.breakout_requests == [
        BreakoutRequest(bus_id=2, kind=BreakoutKind.SOCKETCAN, port="vcan0")
    ]


def test_ethernet_goes_out_on_a_udp_port_to_a_peer(inspector: ScriptedInspector) -> None:
    Simulation(inspector).open_breakout("ETH0", as_="udp", port=47001, peer="127.0.0.1:47000")

    assert inspector.breakout_requests == [
        BreakoutRequest(bus_id=4, kind=BreakoutKind.UDP, number=47001, peer="127.0.0.1:47000")
    ]


def test_a_name_for_a_udp_port_is_a_type_error(inspector: ScriptedInspector) -> None:
    with pytest.raises(TypeError, match="UDP port"):
        Simulation(inspector).open_breakout("ETH0", as_="udp", port="127.0.0.1:47001")


@pytest.mark.parametrize("peer", [None, "", "127.0.0.1:47002"])
def test_a_peer_left_out_of_a_change_is_not_an_empty_one(
    inspector: ScriptedInspector, peer: str | None
) -> None:
    simulation = Simulation(inspector)
    opened = simulation.open_breakout("ETH0", as_="udp", peer="127.0.0.1:47000")

    simulation.change_breakout(opened, overflow="drop", peer=peer)

    assert inspector.breakout_requests[-1].peer == peer
