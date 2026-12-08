"""Triggers on a bus's content and an analog level, built by name (looper-srv#16)."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import (
    AnalogCondition,
    Bus,
    Channel,
    Crossing,
    ExchangeCondition,
    Polarity,
    Simulation,
    SimulationRefusedError,
)


@pytest.fixture
def simulation() -> Simulation:
    """A firmware with a UART and an ADC channel."""
    inspector = ScriptedInspector()
    inspector.buses = (Bus(bus_id=3, kind="uart", name="UART1"),)
    inspector.channels = (Channel(7, "ADC_CH1", "V", "input", 0.0, is_drivable=True),)
    return Simulation(inspector)


def test_contains_looks_for_the_bytes_anywhere_in_what_the_firmware_receives(
    simulation: Simulation,
) -> None:
    condition = simulation.triggers.exchange("UART1", direction="rx", contains=b"OK")

    assert condition == ExchangeCondition(
        3, direction=Crossing.TO_FIRMWARE, pattern=b"OK", anywhere=True
    )


def test_starts_with_looks_at_the_start_of_one_address_s_answer(simulation: Simulation) -> None:
    condition = simulation.triggers.exchange(
        "UART1", direction="tx", starts_with=b"\x01", address=0x48, in_response=True
    )

    assert condition == ExchangeCondition(
        3, direction=Crossing.FROM_FIRMWARE, address=0x48, pattern=b"\x01", in_response=True
    )


def test_an_exchange_condition_is_armed_as_any_other(simulation: Simulation) -> None:
    triggers = simulation.triggers

    armed = triggers.arm(triggers.exchange("UART1", contains=b"OK"))

    assert armed.trigger_id == 1


def test_both_patterns_at_once_are_a_mistake(simulation: Simulation) -> None:
    with pytest.raises(ValueError, match="not both"):
        simulation.triggers.exchange("UART1", contains=b"OK", starts_with=b"O")


def test_an_unknown_direction_names_the_ones_there_are(simulation: Simulation) -> None:
    with pytest.raises(ValueError, match="either, tx, outbound, rx, inbound"):
        simulation.triggers.exchange("UART1", direction="up")


def test_an_unknown_bus_names_the_buses_there_are(simulation: Simulation) -> None:
    with pytest.raises(SimulationRefusedError, match="it has UART1"):
        simulation.triggers.exchange("CAN1")


def test_an_analog_level_is_built_by_the_channel_s_name(simulation: Simulation) -> None:
    triggers = simulation.triggers

    assert triggers.analog("ADC_CH1", rises_above=1.0, hysteresis=0.05) == AnalogCondition(
        7, 1.0, 0.05, Polarity.RISE
    )
    assert triggers.analog("ADC_CH1", falls_below=0.5) == AnalogCondition(
        7, 0.5, 0.0, Polarity.FALL
    )
    assert triggers.analog("ADC_CH1", crosses=2.5) == AnalogCondition(7, 2.5, 0.0, Polarity.ANY)


@pytest.mark.parametrize("levels", [{}, {"rises_above": 1.0, "falls_below": 0.5}])
def test_an_analog_level_needs_exactly_one_level(
    simulation: Simulation, levels: dict[str, float]
) -> None:
    with pytest.raises(ValueError, match="exactly one"):
        simulation.triggers.analog("ADC_CH1", **levels)


def test_an_unknown_channel_names_the_channels_there_are(simulation: Simulation) -> None:
    with pytest.raises(SimulationRefusedError, match="no channel named 'ADC_CH9'; it has ADC_CH1"):
        simulation.triggers.analog("ADC_CH9", crosses=1.0)
