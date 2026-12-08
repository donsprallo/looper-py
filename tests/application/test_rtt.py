"""A board's RTT channel through the port: output read and waited for, input written (BD5)."""

from __future__ import annotations

import pytest

from board_debug_doubles import NO_BOARD
from doubles import ScriptedInspector
from looper import RttBlock, Simulation, SimulationRefusedError

NO_RTT = "blinky.elf has no _SEGGER_RTT and none was found in RAM."


def _board() -> tuple[Simulation, ScriptedInspector]:
    inspector = ScriptedInspector()
    return Simulation(inspector), inspector


def test_the_output_is_read_as_text_across_pages_and_chunks() -> None:
    board, inspector = _board()
    for chunk in (b"tick 1\nti", b"ck 2\n", b"caf\xc3", b"\xa9\n"):
        inspector.firmware_says(chunk)

    assert board.rtt().read_text() == "tick 1\ntick 2\ncafé\n"
    assert board.rtt().read_text(since=2) == "café\n"


def test_bytes_that_are_no_utf8_are_replaced_not_refused() -> None:
    board, inspector = _board()
    inspector.firmware_says(b"\xff ok\n")

    assert board.rtt().read_text() == "\ufffd ok\n"


def test_only_the_channel_asked_for_is_read() -> None:
    board, inspector = _board()
    inspector.firmware_says(b"debug\n", channel=1)
    inspector.firmware_says(b"terminal\n", channel=0)

    assert board.rtt(1).read_text() == "debug\n"


def test_expect_line_goes_on_after_the_line_it_matched() -> None:
    board, inspector = _board()
    inspector.firmware_says(b"boot\r\ntick 1\ntick 2\n")
    terminal = board.rtt()

    first = terminal.expect_line(r"tick \d")
    second = terminal.expect_line(r"tick \d")

    assert (first, second) == ("tick 1", "tick 2")


def test_a_written_line_comes_back_from_the_firmware() -> None:
    board, inspector = _board()
    terminal = board.rtt()

    terminal.write("hello\n")

    assert inspector.rtt_written == [(0, b"hello\n")]
    assert terminal.expect_line("hello", timeout_s=0.5) == "hello"


def test_a_line_that_does_not_come_is_a_timeout_that_says_what_the_server_found() -> None:
    board, inspector = _board()
    inspector.rtt_block = RttBlock(NO_RTT)
    inspector.firmware_says(b"half a line")

    with pytest.raises(TimeoutError, match="no _SEGGER_RTT"):
        board.rtt().expect_line("half a line", timeout_s=0.05)


def test_a_write_to_a_channel_that_is_not_down_is_refused_with_the_server_s_sentence() -> None:
    board, _ = _board()

    with pytest.raises(SimulationRefusedError, match="RTT channel 2 is not a down channel."):
        board.rtt(2).write("x")


def test_rtt_in_a_simulation_is_refused_when_asked_for() -> None:
    simulation, inspector = _board()
    inspector.board_debug_refusal = NO_BOARD

    with pytest.raises(SimulationRefusedError, match="simulation"):
        simulation.rtt()
