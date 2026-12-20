"""The simulated chips' part of the scripted inspector (circuit simulation, stage F)."""

from __future__ import annotations

from looper.application.chip_register_port import HistoryWindow
from looper.application.ports import SimulationRefusedError
from looper.domain.model.register_history import CausedStep, RegisterAccess, RegisterHistory

#: The firmware's last two writes of the expander's latch, the newest first.
OLAT_HISTORY = RegisterHistory(
    accesses=(
        RegisterAccess(
            1_000_000,
            1,
            0x01,
            write=True,
            call_site=0x0800_1234,
            text="MCP23008 OLAT ← 0x01",
            change_text="GP0 0 → 1",
            transfer_text="I2C1 0x20 W 0A 01",
            caused=(CausedStep(1_000_000, "pin LED_MCP high", pin_id=7),),
        ),
        RegisterAccess(500_000, 1, 0x00, write=True, call_site=0, text="MCP23008 OLAT ← 0x00"),
    ),
    total=2,
    summary_text="newest first · MCP23008 OLAT · 2 of 2",
)


class ScriptedChipRegisters:
    """A history to read and the writes a test made, or a board's refusal."""

    def __init__(self) -> None:
        self.register_history = OLAT_HISTORY
        self.history_windows: list[HistoryWindow] = []
        self.pokes: list[tuple[int, int]] = []
        self.undone: list[int] = []
        self.chip_register_refusal = ""

    def read_register_history(self, window: HistoryWindow) -> RegisterHistory:
        self._refuse_on_a_board()
        self.history_windows.append(window)
        return self.register_history

    def write_device_register(self, register_id: int, value: int) -> None:
        self._refuse_on_a_board()
        if value > 0xFF:
            raise SimulationRefusedError(f"0x{value:X} does not fit the 8-bit register")
        self.pokes.append((register_id, value))

    def undo_device_register(self, register_id: int) -> None:
        self._refuse_on_a_board()
        self.undone.append(register_id)

    def _refuse_on_a_board(self) -> None:
        if self.chip_register_refusal:
            raise SimulationRefusedError(self.chip_register_refusal)
