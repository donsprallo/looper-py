"""Reading registers by name: a board's peripherals (BD4, srv#17) or a simulation's chips (F).

The map is asked for once, when `Simulation.registers` is called; a read
names a register as ``PERIPHERAL.REGISTER`` and is sent by its number. A
register whose reading changes the chip is left unread unless the test asks
for that with ``with_side_effects=True``, as the server's window does with
its "Read once".

In a simulation the peripherals are the chips with a register file
(``U3 MCP23017.OLATA``); there a test can also read who accessed a
register, and write one as an injected fault (`poke`) that it undoes.
"""

from __future__ import annotations

from types import TracebackType

from looper.application.arguments import microseconds_of, whole_number
from looper.application.call_site_window import call_sites_by_address
from looper.application.chip_register_port import HistoryWindow
from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model.register_history import RegisterHistory
from looper.domain.model.registers import Peripheral, PeripheralRegister, RegisterMap, RegisterValue


class Registers:
    """The registers of the chip at the probe, or of the simulation's chips."""

    def __init__(self, inspector: Inspector, register_map: RegisterMap) -> None:
        self._inspector = inspector
        self._map = register_map

    @property
    def available(self) -> bool:
        """Whether there is a map: an SVD file for the chip, or a described simulated chip."""
        return not self._map.unavailable_text

    @property
    def unavailable_text(self) -> str:
        """Why there is no map, with what to do; empty when there is one."""
        return self._map.unavailable_text

    @property
    def not_simulated_text(self) -> str:
        """In a simulation: why the MCU's own peripherals have no registers; empty on a board."""
        return self._map.not_simulated_text

    @property
    def source_text(self) -> str:
        """``STM32L151.svd · 58 peripherals · 1 204 registers``, ``Simulation · 3 chips · …``."""
        return self._map.source_text

    @property
    def peripherals(self) -> tuple[Peripheral, ...]:
        """The chip's peripherals in the SVD's order, or the simulation's chips."""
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
        """Read the register ``PERIPHERAL.REGISTER``, such as ``GPIOA.IDR`` or ``MCP23008.OLAT``.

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

    def history(
        self,
        path: str = "",
        *,
        since_s: float = 0.0,
        until_s: float | None = None,
        writes_only: bool = False,
        most: int = 0,
    ) -> RegisterHistory:
        """Who read and wrote a simulated chip's registers, newest first, each with its line.

        ``registers.history("MCP23008.OLAT", writes_only=True).accesses[0]``
        is the firmware's last write of the latch; its `site` names the line
        that made it (``mcp_led.c:41 in mcp_led_set()``).

        Args:
            path: ``CHIP.REGISTER`` for one register, ``CHIP`` for every
                register of a chip, empty for every register of every chip.
            since_s: The stretch's start in simulated seconds.
            until_s: Its end; None up to now.
            writes_only: Leave the reads out.
            most: The newest this many; 0 for the server's default (500).

        Raises:
            SimulationRefusedError: If this is a board, or there is no map.
            KeyError: If the map has no such chip or register.
        """
        window = HistoryWindow(
            register_ids=self._ids_of(path),
            from_us=microseconds_of("since_s", since_s),
            to_us=0 if until_s is None else microseconds_of("until_s", until_s),
            writes_only=writes_only,
            most=whole_number("most", most),
        )
        history = self._inspector.read_register_history(window)
        sites = call_sites_by_address(self._inspector, (one.call_site for one in history.accesses))
        return history.with_sites(sites)

    def poke(self, path: str, value: int) -> RegisterPoke:
        """Write a simulated chip's register as a bus transfer would: an injected fault.

        The chip does what the write tells it -- an output latch drives its
        pins -- but the firmware does not know: its own copy stays as it was.
        The value read is marked `poked` until the write is undone, by
        `RegisterPoke.undo`, by leaving its ``with`` block, or by a restart.

        Raises:
            SimulationRefusedError: If this is a board, or the value does not
                fit the register; the message is the server's sentence.
            KeyError: If the map has no such register.
        """
        register = self.describe(path)
        self._inspector.write_device_register(register.register_id, value)
        return RegisterPoke(self._inspector, register.register_id)

    def undo(self, path: str) -> None:
        """Restore what a poked register held before this session's first poke of it.

        Raises:
            SimulationRefusedError: If this is a board.
            KeyError: If the map has no such register.
        """
        self._inspector.undo_device_register(self.describe(path).register_id)

    def _ids_of(self, path: str) -> tuple[int, ...]:
        """The registers `path` names: one, a chip's, or none for all of them."""
        if not path:
            return ()
        if not self.available:
            raise SimulationRefusedError(self._map.unavailable_text)
        if "." in path:
            return (self._map.register(path).register_id,)
        return tuple(register.register_id for register in self._map.peripheral(path).registers)


class RegisterPoke:
    """A register a test wrote as a fault; undone by `undo` or at the end of a ``with`` block."""

    def __init__(self, inspector: Inspector, register_id: int) -> None:
        self._inspector = inspector
        self._register_id = register_id

    def undo(self) -> None:
        """Restore what the register held before the session's first poke of it."""
        self._inspector.undo_device_register(self._register_id)

    def __enter__(self) -> RegisterPoke:
        return self

    def __exit__(
        self,
        exception_type: type[BaseException] | None,
        exception: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.undo()
