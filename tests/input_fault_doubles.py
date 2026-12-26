"""The inputs' part of the scripted inspector: the faults a test set, and a refused one."""

from __future__ import annotations

from looper.application.ports import SimulationRefusedError
from looper.domain.model.input_faults import InputFault, InputFaultKind


class ScriptedInputFaults:
    """Writes every fault down, and refuses an open wire without a value as the server does."""

    def __init__(self) -> None:
        self.input_faults: list[InputFault] = []

    def set_input_fault(self, fault: InputFault) -> None:
        if fault.kind is InputFaultKind.OPEN and fault.value is None:
            raise SimulationRefusedError("This fault needs the value the input reads with it.")
        self.input_faults.append(fault)
