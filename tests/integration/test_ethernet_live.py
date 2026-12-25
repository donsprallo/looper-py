"""The Ethernet bus of the fixture ethernet_node, without a socket (looper-srv#41).

The node logs a value every 10 ms in a TECMP frame, answers ARP and counts
what it receives. Two of them run at once here, each in a folder of its own.

Needs a looper-docs checkout with the fixture beside this one and a C
compiler, and skips without them.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator
from pathlib import Path

import pytest

import looper
from looper import EthernetFrame, mac_address
from looper.decoding import tecmp
from server_under_test import FIXTURES, run_alone, server_command

NODE = FIXTURES / "ethernet_node"
TECMP, ARP = tecmp.ETHERTYPE, 0x0806
NODE_MAC, NODE_IP = mac_address("02:00:00:00:00:10"), bytes([192, 168, 0, 16])
CLIENT_MAC, CLIENT_IP = mac_address("02:00:00:00:00:99"), bytes([192, 168, 0, 99])


@pytest.fixture(autouse=True)
def _what_it_needs() -> None:
    if not (NODE / "looper.toml").is_file():
        pytest.skip(f"no fixture at {NODE}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")


@pytest.fixture
def simulation(_what_it_needs: None) -> Iterator[looper.Simulation]:
    """The node on a halted clock."""
    with run_alone(NODE / "looper.toml", virtual=True) as started:
        yield started


def logged_values(simulation: looper.Simulation) -> list[int]:
    """The value of every TECMP frame, the data of the CAN message in its one entry."""
    frames = simulation.ethernet.frames(ethertype=TECMP)
    entries = [entry for frame in frames for entry in tecmp.decode(frame.payload)]
    return [int.from_bytes(tecmp.can_data(entry).data, "big") for entry in entries]


def test_the_tecmp_frames_are_counted_and_checked(simulation: looper.Simulation) -> None:
    check = simulation.expect()
    check.ethernet().carried(ethertype=TECMP, at_least=10, direction="outbound", source=NODE_MAC)
    check.ethernet().never_carried(ARP)
    check.ethernet().nothing_refused()

    report = check.evaluate(for_seconds=0.105)

    assert report, report.summary
    frames = simulation.ethernet.frames(ethertype=TECMP)
    assert [frame.sim_us // 1000 for frame in frames] == list(range(10, 101, 10))
    assert [int.from_bytes(frame.payload[2:4], "big") for frame in frames] == list(range(10))
    assert logged_values(simulation)[:3] == [5, 10, 15]
    assert (frames[0].source, frames[0].vlan, len(frames[0].raw)) == (NODE_MAC, None, 60)


def test_an_injected_arp_request_is_answered(simulation: looper.Simulation) -> None:
    head = bytes.fromhex("0001080006040001")
    question = head + CLIENT_MAC + CLIENT_IP + bytes(6) + NODE_IP
    request = EthernetFrame(b"\xff" * 6, CLIENT_MAC, ARP, question.ljust(46, b"\0"))

    simulation.ethernet.inject(request)
    simulation.advance(0.002)

    asked, answered = simulation.ethernet.on("ETH0").frames(ARP)
    assert (asked.direction, asked.raw) == ("inbound", request.raw)
    assert (answered.direction, answered.destination) == ("outbound", CLIENT_MAC)
    assert answered.payload[8:18] == NODE_MAC + NODE_IP


def test_a_frame_the_bus_cannot_carry_is_refused(simulation: looper.Simulation) -> None:
    assert simulation.ethernet.bus.address_names

    with pytest.raises(looper.SimulationRefusedError):
        simulation.ethernet.inject(bytes(13))


def test_two_simulations_at_once_keep_their_frames_apart(tmp_path: Path) -> None:
    folders = [tmp_path / name for name in ("first", "second")]
    for folder in folders:
        shutil.copytree(NODE, folder, ignore=shutil.ignore_patterns("build", ".looper"))
    first_toml, second_toml = (folder / "looper.toml" for folder in folders)
    command = server_command()

    with (
        looper.run(first_toml, server=command, virtual=True) as first,
        looper.run(second_toml, server=command, virtual=True) as second,
    ):
        first.advance(0.035)
        second.ethernet.inject(EthernetFrame(NODE_MAC, CLIENT_MAC, 0x88B5, bytes(46)))
        second.advance(0.055)

        assert logged_values(first) == [5, 10, 15]
        assert logged_values(second) == [5, 10, 15, 20, 25]
        assert first.ethernet.frames(0x88B5) == ()
        assert len(second.ethernet.frames(0x88B5)) == 1
