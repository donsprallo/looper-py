"""The board debugging part of the scripted inspector (looper-srv#17): a board at a probe."""

from __future__ import annotations

from looper.application.ports import SimulationRefusedError
from looper.domain.model.target import Target

#: A Nucleo-L152RE that runs.
RUNNING = Target(
    chip="STM32L152RETx",
    core_state="running",
    probe_text="ST-Link V2-1 (0483:3752, 066BFF54)",
)

#: What a server that runs a simulation says when asked about a board.
NO_BOARD = "ObserveTarget answers on a board at a probe; this server runs a simulation."


class ScriptedBoardDebug:
    """Answers as a board at a probe would, or refuses as a simulation does."""

    def __init__(self) -> None:
        self.target = RUNNING
        self.board_debug_refusal = ""

    def read_target(self) -> Target:
        self._refuse_without_a_board()
        return self.target

    def _refuse_without_a_board(self) -> None:
        if self.board_debug_refusal:
            raise SimulationRefusedError(self.board_debug_refusal)
