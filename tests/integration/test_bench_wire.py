"""Wiring the thermostat's HEAT_REQ to the gateway's IGN, run in looper-srv (bench stage 2, L2-3).

The thermostat and the gateway of looper-docs are started apart, as the
development edition (a bench is Pro). The thermostat's server lists the
gateway's pins for a wire at HEAT_REQ, wires it to IGN 50 µs later, and both
restart into one bench host: an edge of HEAT_REQ reaches IGN 50 µs later,
named by its sender. Leaving restarts both alone.

Needs a looper-docs checkout beside this one with the thermostat and gateway
fixtures, a C compiler, and a debug build of looper-srv that runs benches;
skips without them. Each fixture is locked as srv's conformance suite locks it.
"""

from __future__ import annotations

import shutil
import time
from collections.abc import Iterator
from contextlib import ExitStack

import pytest

import looper
from fixture_lock import bench_named, simulation_of
from looper import PinChange, Signal
from server_under_test import FIXTURES, SRV_EXE, server_command

THERMOSTAT = FIXTURES / "thermostat" / "looper.toml"
GATEWAY = FIXTURES / "gateway" / "looper.toml"
DELAY_US = 50
#: Below the thermostat's set point: its heater, and HEAT_REQ with it, goes on.
COLD = 18.0


@pytest.fixture(scope="module")
def pair() -> Iterator[tuple[looper.Simulation, looper.Simulation]]:
    """The thermostat and the gateway, each started alone on a halted clock."""
    if not (THERMOSTAT.is_file() and GATEWAY.is_file()):
        pytest.skip(f"no thermostat and gateway fixtures in {FIXTURES}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    if not SRV_EXE.is_file():
        pytest.skip(f"no looper-srv at {SRV_EXE}")
    with ExitStack() as stack, pytest.MonkeyPatch.context() as environment:
        stack.enter_context(bench_named("thermostat-gateway"))
        stack.enter_context(simulation_of(THERMOSTAT))
        stack.enter_context(simulation_of(GATEWAY))
        environment.setenv("LOOPER_DEV_EDITION", "pro")
        thermostat = stack.enter_context(
            looper.run(THERMOSTAT, virtual=True, server=server_command())
        )
        gateway = stack.enter_context(looper.run(GATEWAY, virtual=True, server=server_command()))
        yield thermostat, gateway


def changes_of(simulation: looper.Simulation, pin: str) -> list[PinChange]:
    """Every recorded change of `pin`, oldest first, once the server has taken them in."""
    pin_id = simulation.pin(pin).pin_id
    for _ in range(40):
        changes = [one for one in all_pin_changes(simulation) if one.pin_id == pin_id]
        if any(one.high for one in changes):
            return changes
        time.sleep(0.1)
    return changes


def all_pin_changes(simulation: looper.Simulation) -> list[PinChange]:
    """The pin changes of the whole recording."""
    found: list[PinChange] = []
    since = 0
    while True:
        page = simulation.read_events(since)
        if page.next_event_seq == since:
            return found
        found += page.pin_changes
        since = page.next_event_seq


def test_the_gateway_offers_ign_for_a_wire_at_heat_req(
    pair: tuple[looper.Simulation, looper.Simulation],
) -> None:
    thermostat, _ = pair

    listing = thermostat.wire_candidates("HEAT_REQ", delay_us=DELAY_US)
    gateway = listing.running("gateway")

    assert listing.title == "Wire HEAT_REQ of thermostat to another device"
    assert gateway.joinable, gateway.reason_text
    assert "IGN" in [pin.label for pin in gateway.pins if pin.fits]
    assert listing.speed_text == ""


def test_an_edge_of_heat_req_reaches_ign_after_the_delay_named_by_its_sender(
    pair: tuple[looper.Simulation, looper.Simulation],
) -> None:
    thermostat, gateway = pair
    peer = thermostat.wire_candidates("HEAT_REQ", delay_us=DELAY_US).running("gateway")

    wired = thermostat.wire("HEAT_REQ", peer=peer, peer_pin="IGN", delay_us=DELAY_US)
    gateway.wait_for_bench()
    thermostat.apply_signal(thermostat.channel("TEMPERATURE").channel_id, Signal(offset=COLD))
    thermostat.advance(0.1)
    sent = next(one for one in changes_of(thermostat, "HEAT_REQ") if one.high)
    received = next(one for one in changes_of(gateway, "IGN") if one.high)
    follows = gateway.pin("IGN").drive_text
    thermostat.leave_bench()
    gateway.wait_for_bench(looper.BenchPhase.ALONE)

    (wire,) = wired.wires
    assert (wire.from_pin, wire.to_device, wire.to_pin, wire.outgoing) == (
        "HEAT_REQ",
        "gateway",
        "IGN",
        True,
    )
    assert wire.text == f"HEAT_REQ → gateway · IGN · +{DELAY_US} µs"
    assert received.sim_us == sent.sim_us + DELAY_US
    assert (received.source, received.sender_device) == ("link", "thermostat")
    assert follows == "gateway's IGN follows thermostat's HEAT_REQ on the bench"
