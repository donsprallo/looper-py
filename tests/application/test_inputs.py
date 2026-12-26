"""Faults at the inputs from a test: by name, by the input itself, and what is refused."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import InputFaultKind, Simulation, SimulationRefusedError
from looper.domain.model.input_faults import InputFault
from looper.domain.model.readings import Channel, Pin


@pytest.fixture
def inspector() -> ScriptedInspector:
    """A button, a sensor, and a pin and a channel that share a name."""
    built = ScriptedInspector()
    built.pins = (Pin(3, "BUTTON", "high", True), Pin(4, "KEY", "high", True))
    built.channels = (
        Channel(1, "POT", "V", "input", 1.0, True),
        Channel(2, "KEY", "V", "input", 1.0, True),
    )
    return built


def test_a_fault_goes_to_the_pin_or_the_channel_of_the_name(inspector: ScriptedInspector) -> None:
    inputs = Simulation(inspector).inputs

    inputs.set_fault("POT", "short_to_ground")
    inputs.set_fault("BUTTON", InputFaultKind.STUCK, value=0, until_restart=True)
    inputs.clear_fault("POT")

    assert inspector.input_faults == [
        InputFault(InputFaultKind.SHORT_TO_GROUND, channel_id=1),
        InputFault(InputFaultKind.STUCK, pin_id=3, value=0, until_restart=True),
        InputFault(InputFaultKind.NONE, channel_id=1),
    ]


def test_two_inputs_of_one_name_are_told_apart_by_the_input(inspector: ScriptedInspector) -> None:
    simulation = Simulation(inspector)

    with pytest.raises(ValueError, match="a pin and a channel are called KEY"):
        simulation.inputs.set_fault("KEY", "SHORT_TO_GROUND")
    simulation.inputs.set_fault(simulation.pin("KEY"), "SHORT_TO_GROUND")
    simulation.inputs.clear_fault(simulation.channel("KEY"))

    named = [(fault.pin_id, fault.channel_id) for fault in inspector.input_faults]
    assert named == [(4, None), (None, 2)]


def test_a_name_nobody_has_and_a_kind_that_is_no_fault_are_refused(
    inspector: ScriptedInspector,
) -> None:
    inputs = Simulation(inspector).inputs

    with pytest.raises(SimulationRefusedError, match="no input called POTI; there are: BUTTON"):
        inputs.set_fault("POTI", "SHORT_TO_GROUND")
    with pytest.raises(ValueError, match="BROKEN is no fault: write STUCK"):
        inputs.set_fault("POT", "BROKEN")
    with pytest.raises(ValueError, match="NONE is no fault"):
        inputs.set_fault("POT", "NONE")
    with pytest.raises(SimulationRefusedError, match="needs the value"):
        inputs.set_fault("POT", "OPEN")
    assert inspector.input_faults == []
