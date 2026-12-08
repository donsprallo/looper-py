"""Reading a board's peripheral registers by name (board debugging BD4, looper-srv#17).

The map is asked for once, when `Simulation.registers` is called; a read
names a register as ``PERIPHERAL.REGISTER`` and is sent by its number. A
register whose reading changes the chip is left unread unless the test asks
for that with ``with_side_effects=True``, as the server's window does with
its "Read once".
"""

from __future__ import annotations

from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model.registers import Peripheral, PeripheralRegister, RegisterMap, RegisterValue


class Registers:
    """The chip's peripheral registers, read through the probe."""

    def __init__(self, inspector: Inspector, register_map: RegisterMap) -> None:
        self._inspector = inspector
        self._map = register_map

    @property
    def available(self) -> bool:
        """Whether there is a map: the definition names the chip's SVD file."""
        return not self._map.unavailable_text

    @property
    def unavailable_text(self) -> str:
        """Why there is no map, with what to do; empty when there is one."""
        return self._map.unavailable_text

    @property
    def source_text(self) -> str:
        """``STM32L151.svd · 58 peripherals · 1 204 registers``."""
        return self._map.source_text

    @property
    def peripherals(self) -> tuple[Peripheral, ...]:
        """The chip's peripherals, in the SVD's order."""
        return self._map.peripherals

    def describe(self, path: str) -> PeripheralRegister:
        """The register ``PERIPHERAL.REGISTER`` as the SVD describes it.

        Raises:
            SimulationRefusedError: If there is no map; the message says why.
            KeyError: If the map has no such register.
        """
        if not self.available:
            raise SimulationRefusedError(self._map.unavailable_text)
        return self._map.register(path)

    def read(self, path: str, *, with_side_effects: bool = False) -> RegisterValue:
        """Read the register ``PERIPHERAL.REGISTER``, such as ``GPIOA.IDR``, from the chip.

        A register whose reading changes the chip comes back with `read`
        False unless `with_side_effects` is set; a write-only one always does.

        Raises:
            SimulationRefusedError: If there is no map, or the server refuses
                the read; the message says why.
            KeyError: If the map has no such register.
        """
        register = self.describe(path)
        values = self._inspector.read_registers((register.register_id,), with_side_effects)
        found = next((one for one in values if one.register_id == register.register_id), None)
        if found is None:
            raise SimulationRefusedError(f"the server did not read {path}")
        return found
