"""The decoders of the CAN buses through the port (looper-srv#42)."""

from __future__ import annotations

from pathlib import Path

import pytest

from doubles import ScriptedInspector
from looper import Bus, Simulation, SimulationRefusedError
from looper.domain.model.bus_decoders import DecoderRequest


@pytest.fixture
def inspector() -> ScriptedInspector:
    scripted = ScriptedInspector()
    scripted.buses = (Bus(4, "can", "CAN1"),)
    return scripted


def test_a_decoder_is_added_replaced_and_removed(inspector: ScriptedInspector) -> None:
    simulation = Simulation(inspector)

    old = simulation.add_bus_decoder("CAN1", Path("a.dbc"), messages=["Status"], prefix="hv")
    new = simulation.add_bus_decoder("CAN1", "b.dbc", direction=None, replaces=old)

    assert inspector.decoder_requests == [
        DecoderRequest(4, "a.dbc", "hv", ("Status",)),
        DecoderRequest(4, "b.dbc", direction=None, replaces_decoder_id=old.decoder_id),
    ]
    assert simulation.bus_decoders() == (new,)
    simulation.remove_bus_decoder(new)
    assert simulation.bus_decoders() == ()


def test_a_bus_or_a_direction_there_is_not_is_refused(inspector: ScriptedInspector) -> None:
    simulation = Simulation(inspector)

    with pytest.raises(SimulationRefusedError, match="no bus named 'CAN9'; it has CAN1"):
        simulation.add_bus_decoder("CAN9", "a.dbc")
    with pytest.raises(ValueError, match="'sent' is no direction"):
        simulation.add_bus_decoder("CAN1", "a.dbc", direction="sent")
    assert not inspector.decoder_requests
