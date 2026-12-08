"""A board at a probe through the port: its core (looper-srv#17, BD1)."""

from __future__ import annotations

import pytest

from board_debug_doubles import NO_BOARD
from doubles import ScriptedInspector
from looper import Simulation, SimulationRefusedError, Target


def _board() -> tuple[Simulation, ScriptedInspector]:
    inspector = ScriptedInspector()
    return Simulation(inspector), inspector


def test_the_target_says_which_chip_runs() -> None:
    board, _ = _board()

    target = board.target()

    assert (target.chip, target.core_state) == ("STM32L152RETx", "running")


def test_a_halted_core_says_where_and_why() -> None:
    board, inspector = _board()
    inspector.target = Target(
        chip="STM32L152RETx",
        core_state="halted",
        pc_text="0x080000c4 main.c:57",
        halt_reason_text="halted by request at main.c:57",
        halted_at=("src/main.c", 57),
    )

    target = board.target()

    assert target.halted_at == ("src/main.c", 57)
    assert target.halt_reason_text == "halted by request at main.c:57"


def test_a_simulation_refuses_the_target_with_the_server_s_sentence() -> None:
    simulation, inspector = _board()
    inspector.board_debug_refusal = NO_BOARD

    with pytest.raises(SimulationRefusedError, match="this server runs a simulation"):
        simulation.target()


def test_a_watch_is_written_on_a_board_as_in_a_simulation() -> None:
    board, inspector = _board()

    board.write_variable(100, 7.0)

    assert inspector.written == [(100, 7.0)]
