"""A board at a probe through the port: its core and its fault (looper-srv#17, BD1, BD3)."""

from __future__ import annotations

from dataclasses import replace

import pytest

from board_debug_doubles import NO_BOARD, RUNNING
from doubles import ScriptedInspector
from looper import BoardFault, FaultBit, Simulation, SimulationRefusedError, Target

#: A UsageFault the firmware's division by zero raised at main.c:61.
DIVBYZERO = BoardFault(
    kind="usage",
    title="UsageFault: division by zero",
    short="UsageFault · DIVBYZERO",
    bits=(FaultBit("CFSR.UFSR", "DIVBYZERO", "An integer division by zero."),),
    stacked_place=("src/main.c", 61),
)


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


def test_a_running_board_has_no_fault_for_a_hil_test_to_check() -> None:
    board, _ = _board()

    assert board.target().fault is None


def test_a_fault_names_its_cause_and_the_stacked_line() -> None:
    board, inspector = _board()
    inspector.target = replace(RUNNING, core_state="halted", fault=DIVBYZERO)

    fault = board.target().fault

    assert fault is not None
    assert fault.bit("DIVBYZERO").register == "CFSR.UFSR"
    assert fault.stacked_place == ("src/main.c", 61)


def test_a_bit_that_is_not_set_is_a_key_error_that_names_the_ones_that_are() -> None:
    with pytest.raises(KeyError, match="DIVBYZERO"):
        DIVBYZERO.bit("PRECISERR")
