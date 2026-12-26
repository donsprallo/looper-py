"""What the port does about faults at the inputs, apart from the rest so that both stay readable."""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.input_faults import InputFault


class InputFaultInspector(ABC):
    """``SetInputFault``."""

    @abstractmethod
    def set_input_fault(self, fault: InputFault) -> None:
        """Set a fault at an input in place of the one it had, or clear it.

        Raises:
            SimulationRefusedError: If the input can have no such fault; the server's sentence.
        """
