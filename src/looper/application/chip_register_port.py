"""What the port answers about the registers of a simulation's chips (circuit simulation, stage F).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. The map and the values come through `BoardDebugInspector`'s
``describe_registers`` and ``read_registers``, which a simulation answers
for its chips; these add who accessed a register, and writing one as an
injected fault. A board refuses both: its registers are only read.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass

from looper.domain.model.register_history import RegisterHistory


@dataclass(frozen=True)
class HistoryWindow:
    """Which accesses a history holds.

    Attributes:
        register_ids: The registers; none for every register of every chip.
        from_us: The stretch's start.
        to_us: Its end; 0 up to now.
        writes_only: Leave the reads out.
        most: The newest this many; 0 for the server's default.
    """

    register_ids: Sequence[int] = ()
    from_us: int = 0
    to_us: int = 0
    writes_only: bool = False
    most: int = 0


class ChipRegisterInspector(ABC):
    """``ReadRegisterHistory`` and ``WriteDeviceRegister``."""

    @abstractmethod
    def read_register_history(self, window: HistoryWindow) -> RegisterHistory:
        """The accesses to the registers in a stretch of simulated time, newest first.

        Raises:
            SimulationRefusedError: If there is no simulation with chips here.
        """

    @abstractmethod
    def write_device_register(self, register_id: int, value: int) -> None:
        """Write a chip's register as a bus transfer would: a fault, marked until undone.

        Raises:
            SimulationRefusedError: If the value does not fit, or there is no
                simulation; the message is the server's sentence.
        """

    @abstractmethod
    def undo_device_register(self, register_id: int) -> None:
        """Restore what the register held before the session's first write of it.

        Raises:
            SimulationRefusedError: If there is no simulation.
        """
