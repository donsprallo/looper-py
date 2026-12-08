"""Wiring a pin to another device's pin on a bench (bench stage 2, L2-3), scripted."""

from __future__ import annotations

import pytest

from bench_doubles import SLOW_WIRE
from doubles import ScriptedInspector
from looper import BenchPhase, Bus, Pin, Simulation, SimulationRefusedError
from looper.domain.model.bench import JoinKind, JoinPorts

CAN1 = Bus(bus_id=1, kind="can", name="CAN1", accepts_messages=True)
HEAT_REQ = Pin(pin_id=4, name="HEAT_REQ", level="low", is_drivable=False)


def a_thermostat() -> tuple[ScriptedInspector, Simulation]:
    inspector = ScriptedInspector()
    inspector.buses = (CAN1,)
    inspector.pins = (HEAT_REQ,)
    return inspector, Simulation(inspector)


def test_a_wire_asks_for_the_peer_s_pins_with_its_delay_and_joins_both_pins() -> None:
    inspector, thermostat = a_thermostat()
    gateway = thermostat.join_candidates("CAN1").running("gateway")

    state = thermostat.wire("HEAT_REQ", peer=gateway, peer_pin="WAKE", delay_us=50)

    assert state.phase is BenchPhase.ON_BENCH
    assert inspector.asked_ports[1:] == [
        JoinPorts(JoinKind.PIN, pin_id=4, delay_us=50),
        JoinPorts(JoinKind.PIN, pin_id=4, peer_pin_id=9, delay_us=50),
    ]
    assert inspector.joins == [(0, "gw-1", 0)]


def test_without_a_peer_pin_the_one_the_server_preselected_is_wired() -> None:
    inspector, thermostat = a_thermostat()
    gateway = thermostat.wire_candidates("HEAT_REQ", delay_us=50).running("gateway")

    thermostat.wire("HEAT_REQ", peer=gateway, delay_us=50)

    assert inspector.asked_ports[-1].peer_pin_id == 8


def test_the_candidates_of_a_wire_name_the_peer_s_pins_and_what_a_short_delay_costs() -> None:
    _, thermostat = a_thermostat()

    short = thermostat.wire_candidates("HEAT_REQ", delay_us=9)
    gateway = short.running("gateway")

    assert short.speed_text == SLOW_WIRE
    assert thermostat.wire_candidates("HEAT_REQ", delay_us=50).speed_text == ""
    assert gateway.preselected_pin is not None
    assert gateway.preselected_pin.label == "IGN"
    assert [pin.label for pin in gateway.pins if not pin.fits] == ["LED"]


def test_a_pin_the_firmware_lacks_is_a_refusal_that_names_those_it_has() -> None:
    _, thermostat = a_thermostat()

    with pytest.raises(SimulationRefusedError, match="no pin named 'HEAT'; it has HEAT_REQ"):
        thermostat.wire_candidates("HEAT", delay_us=50)


def test_a_peer_pin_it_lacks_is_a_refusal_that_names_those_it_offers() -> None:
    _, thermostat = a_thermostat()
    gateway = thermostat.wire_candidates("HEAT_REQ", delay_us=50).running("gateway")

    with pytest.raises(SimulationRefusedError, match="it offers LED, IGN, WAKE"):
        thermostat.wire("HEAT_REQ", peer=gateway, peer_pin="RESET", delay_us=50)


def test_a_wire_that_did_not_go_through_is_a_refusal_with_the_server_s_sentence() -> None:
    inspector, thermostat = a_thermostat()
    inspector.bench_failure = "gateway's IGN is driven by the signal graph."
    gateway = thermostat.wire_candidates("HEAT_REQ", delay_us=50).running("gateway")

    with pytest.raises(SimulationRefusedError, match="driven by the signal graph"):
        thermostat.wire("HEAT_REQ", peer=gateway, peer_pin="IGN", delay_us=50)
