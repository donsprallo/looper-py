"""A board's peripheral registers through the port, read by name (looper-srv#17, BD4)."""

from __future__ import annotations

import pytest

from board_debug_doubles import NO_BOARD
from doubles import ScriptedInspector
from looper import RegisterMap, Simulation, SimulationRefusedError

NO_SVD = "Name the chip's SVD file in [target] svd; it comes with the chip's CMSIS pack."


def _board() -> tuple[Simulation, ScriptedInspector]:
    inspector = ScriptedInspector()
    return Simulation(inspector), inspector


def test_a_register_is_read_by_its_name_and_its_fields_are_named() -> None:
    board, inspector = _board()

    value = board.registers().read("GPIOA.IDR")

    assert (value.read, value.display_value) == (True, "0x0000_0020")
    assert value.field("IDR5").value == 1
    assert inspector.register_reads == [((1,), False)]


def test_a_register_that_changes_the_chip_is_read_only_when_asked() -> None:
    board, inspector = _board()
    registers = board.registers()

    unasked = registers.read("USART2.SR")
    asked = registers.read("USART2.SR", with_side_effects=True)

    assert (unasked.read, unasked.raw) == (False, 0)
    assert asked.field("RXNE").value == 1
    assert registers.describe("USART2.SR").side_effect_text.startswith("Reading clears RXNE")
    assert inspector.register_reads == [((2,), False), ((2,), True)]


def test_a_register_the_map_does_not_have_is_a_key_error() -> None:
    board, _ = _board()

    with pytest.raises(KeyError, match="GPIOZ.IDR"):
        board.registers().read("GPIOZ.IDR")


def test_a_field_the_register_does_not_have_names_the_ones_it_has() -> None:
    board, _ = _board()
    value = board.registers().read("GPIOA.IDR")

    with pytest.raises(KeyError, match="IDR5"):
        value.field("IDR6")


def test_without_an_svd_the_map_says_how_to_name_one_and_a_read_is_refused_with_it() -> None:
    board, inspector = _board()
    inspector.register_map = RegisterMap(unavailable_text=NO_SVD)
    registers = board.registers()

    assert (registers.available, registers.unavailable_text) == (False, NO_SVD)
    with pytest.raises(SimulationRefusedError, match=r"\[target\] svd"):
        registers.read("GPIOA.IDR")
    assert inspector.register_reads == []


def test_registers_in_a_simulation_are_refused_with_the_server_s_sentence() -> None:
    simulation, inspector = _board()
    inspector.board_debug_refusal = NO_BOARD

    with pytest.raises(SimulationRefusedError, match="simulation"):
        simulation.registers()
