"""The Ethernet bus of the fixture ethernet_node on a UDP port of this computer (looper-srv#41).

A socket of this process is the tool: it asks for the node's address, gets
the frames the node logs, and sends more than the bus has room for.

Needs a looper-docs checkout with the fixture beside this one and a C
compiler, and skips without them, and with a looper-srv or a looper-rt that
opens no Ethernet bus on a UDP port.
"""

from __future__ import annotations

import shutil
import socket
import time
from collections.abc import Iterator

import pytest

import looper
from looper import EthernetFrame, EthernetLoss, mac_address
from looper.decoding import tecmp
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "ethernet_node" / "looper.toml"
ARP, OTHER = 0x0806, 0x88B5
NODE_MAC, NODE_IP = mac_address("02:00:00:00:00:10"), bytes([192, 168, 0, 16])
TOOL_MAC, TOOL_IP = mac_address("02:00:00:00:00:99"), bytes([192, 168, 0, 99])
#: How many frames one direction of a bus holds.
QUEUE = 32
#: How long a datagram on the loopback may take, in wall-clock seconds; far more than it does.
PATIENCE = 10.0


@pytest.fixture
def simulation() -> Iterator[looper.Simulation]:
    """The node on a halted clock."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with run_alone(DEFINITION, virtual=True) as started:
        try:
            available = started.breakout_kinds("ETH0").kind("udp").available
        except (KeyError, looper.SimulationRefusedError):
            available = False
        if not available:
            pytest.skip("this looper-srv or its looper-rt opens no Ethernet bus on a UDP port")
        yield started


@pytest.fixture
def tool() -> Iterator[socket.socket]:
    """A program of this computer with a UDP port of its own."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as made:
        made.bind(("127.0.0.1", 0))
        made.settimeout(PATIENCE)
        yield made


def _run_until(simulation: looper.Simulation, field: str, wanted: int) -> looper.Breakout:
    """Run in small steps until a count of the breakout is there."""
    deadline = time.monotonic() + PATIENCE
    view = simulation.breakouts().on("ETH0")
    while getattr(view, field) < wanted and time.monotonic() < deadline:
        simulation.advance(0.0001)
        view = simulation.breakouts().on("ETH0")
    assert getattr(view, field) == wanted, view
    return view


def _name_of(tool: socket.socket) -> str:
    return f"127.0.0.1:{tool.getsockname()[1]}"


def test_a_socket_asks_and_gets_the_firmware_s_answer(
    simulation: looper.Simulation, tool: socket.socket
) -> None:
    opened = simulation.open_breakout("ETH0", as_="udp")
    question = bytes.fromhex("0001080006040001") + TOOL_MAC + TOOL_IP + bytes(6) + NODE_IP
    request = EthernetFrame(b"\xff" * 6, TOOL_MAC, ARP, question.ljust(46, b"\0"))

    tool.sendto(request.raw, (opened.listen_address, opened.number))
    _run_until(simulation, "count_in", 1)
    simulation.advance(0.002)
    answer = tool.recv(2048)

    assert answer[:14] == TOOL_MAC + NODE_MAC + b"\x08\x06"
    (asked,) = simulation.bus_records("ETH0", sender="host")
    assert (asked.payload, asked.from_host) == (request.raw, True)


def test_a_named_peer_gets_the_first_frame_and_can_be_changed(
    simulation: looper.Simulation, tool: socket.socket
) -> None:
    opened = simulation.open_breakout("ETH0", as_="udp", peer=_name_of(tool))

    simulation.advance(0.012)

    assert opened.peer == _name_of(tool)
    assert int.from_bytes(tool.recv(2048)[12:14], "big") == tecmp.ETHERTYPE
    assert simulation.change_breakout(opened, overflow="drop").peer == _name_of(tool)
    assert simulation.change_breakout(opened, peer="").peer == ""


def test_drop_loses_what_a_full_bus_has_no_room_for_and_each_frame_says_why(
    simulation: looper.Simulation, tool: socket.socket
) -> None:
    opened = simulation.open_breakout("ETH0", as_="udp", overflow="drop")
    for number in range(QUEUE + 8):
        frame = EthernetFrame(NODE_MAC, TOOL_MAC, OTHER, bytes([number]) * 46)
        tool.sendto(frame.raw, ("127.0.0.1", opened.number))
    time.sleep(0.5)  # so that one boundary finds them all

    _run_until(simulation, "dropped_in", 8)
    lost = [frame for frame in simulation.ethernet.frames(OTHER) if not frame.accepted]

    assert [frame.payload[0] for frame in lost] == list(range(QUEUE, QUEUE + 8))
    assert {frame.loss for frame in lost} == {EthernetLoss.QUEUE_FULL}
    assert "queue" in lost[0].refused_text


def test_what_is_no_frame_and_who_is_beyond_this_computer_are_refused(
    simulation: looper.Simulation, tool: socket.socket
) -> None:
    # An address of a network for documentation (RFC 5737): nobody's.
    with pytest.raises(looper.SimulationRefusedError, match="is beyond this computer"):
        simulation.open_breakout("ETH0", as_="udp", peer="192.0.2.1:47000")
    opened = simulation.open_breakout("ETH0", as_="udp")

    tool.sendto(bytes(13), ("127.0.0.1", opened.number))

    assert _run_until(simulation, "refused_in", 1).count_in == 0
    assert simulation.bus_records("ETH0", sender="host") == ()
