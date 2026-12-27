"""A board attached to from a test, at the fake probe of a debug looper-srv (looper-srv#17).

`looper.attach_board` starts ``looper-srv hardware --probe fake`` for the
debug firmware of looper-srv (``tests/fixtures/nucleo_debug``). The fake
probe exists only in a debug build with looper Pro compiled in; the
development edition (``LOOPER_DEV_EDITION=pro``) unlocks it without a
licence file. Skips when there is no such looper-srv checkout beside this
one, or its build lacks what a test asks for.
"""

from __future__ import annotations

import json
import os
from collections.abc import Iterator
from pathlib import Path

import pytest

import looper
from server_under_test import SRV_EXE, server_command

#: The looper-srv checkout the server comes from.
SRV_CHECKOUT = Path(os.environ.get("LOOPER_SRV", SRV_EXE.parents[2]))
#: The debug firmware's definition there.
DEFINITION = SRV_CHECKOUT / "tests" / "fixtures" / "nucleo_debug" / "looper.toml"
#: looper-srv's own test SVD: GPIOA, GPIOB, RCC, and USART2 whose SR clears RXNE on a read.
TEST_SVD = SRV_CHECKOUT / "conformance" / "fixtures" / "svd" / "looper_test.svd"


def _attached(definition: Path) -> looper.Simulation:
    """The fake board, or a skip when this looper-srv has no fake probe."""
    try:
        return looper.attach_board(definition, probe="fake", server=server_command())
    except looper.ServerStartError as error:
        pytest.skip(f"this looper-srv serves no fake board: {error}")


@pytest.fixture
def board(monkeypatch: pytest.MonkeyPatch) -> Iterator[looper.Simulation]:
    """The fake board of the debug firmware, licensed by the development edition."""
    _licensed(monkeypatch, DEFINITION)
    with _attached(DEFINITION) as attached:
        yield attached


@pytest.fixture
def board_with_svd(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[looper.Simulation]:
    """The fake board of the debug firmware, its [target] naming looper-srv's test SVD."""
    _licensed(monkeypatch, TEST_SVD)
    elf = DEFINITION.parent / "nucleo_debug.elf"
    definition = tmp_path / "looper.toml"
    lines = [
        "[target]",
        'chip = "STM32L152RETx"',
        f"elf = {json.dumps(str(elf))}",
        f"svd = {json.dumps(str(TEST_SVD))}",
    ]
    definition.write_text("\n".join(lines) + "\n", encoding="utf-8")
    with _attached(definition) as attached:
        yield attached


def _licensed(monkeypatch: pytest.MonkeyPatch, needed: Path) -> None:
    """Skip without the server and the file; otherwise unlock Pro by the development edition."""
    if not SRV_EXE.is_file() or not needed.is_file():
        pytest.skip(f"no looper-srv debug build with {needed}")
    monkeypatch.setenv("LOOPER_DEV_EDITION", "pro")
    monkeypatch.delenv("LOOPER_LICENSE", raising=False)


def _needs(board: looper.Simulation, capability: str) -> None:
    if capability not in board.description.capabilities:
        pytest.skip(f"this looper-srv does not offer {capability} yet")


def test_the_board_runs_at_the_fake_probe(board: looper.Simulation) -> None:
    target = board.target()

    assert (target.chip, target.core_state, target.problem_text) == (
        "STM32L152RETx",
        "running",
        "",
    )


def test_a_global_is_written_on_the_board_and_read_back(board: looper.Simulation) -> None:
    _needs(board, "board_writes")
    blink_ms = next(one for one in board.variables() if one.path == "blink_ms")
    watch = board.watch_variable(blink_ms.variable_id)

    board.write_variable(watch.channel_id, 50)

    assert board.watches()[0].display_value == "50"


def test_a_global_in_flash_is_refused_with_the_server_s_sentence(board: looper.Simulation) -> None:
    _needs(board, "board_writes")
    version = next(one for one in board.variables() if one.path == "firmware_version")
    watch = board.watch_variable(version.variable_id)

    with pytest.raises(looper.SimulationRefusedError, match="looper writes RAM only"):
        board.write_variable(watch.channel_id, 3)


def test_a_running_board_has_no_fault(board: looper.Simulation) -> None:
    _needs(board, "fault_analysis")

    assert board.target().fault is None


def test_a_register_is_read_by_name_with_its_fields(board_with_svd: looper.Simulation) -> None:
    _needs(board_with_svd, "peripheral_registers")
    registers = board_with_svd.registers()

    odr = registers.read("GPIOA.ODR")
    status = registers.read("USART2.SR")

    assert registers.source_text.startswith("looper_test.svd")
    assert (odr.read, odr.field("ODR5").value) == (True, 1)
    assert not status.read, "reading it would clear RXNE"


def test_without_an_svd_the_registers_say_how_to_name_one(board: looper.Simulation) -> None:
    _needs(board, "peripheral_registers")
    registers = board.registers()

    assert "[target] svd" in registers.unavailable_text
    with pytest.raises(looper.SimulationRefusedError, match=r"\[target\] svd"):
        registers.read("GPIOA.ODR")


def test_the_firmware_s_rtt_lines_are_waited_for(board: looper.Simulation) -> None:
    _needs(board, "rtt")
    terminal = board.rtt()

    first = terminal.expect_line(r"^tick \d+$", timeout_s=5.0)
    second = terminal.expect_line(r"^tick \d+$", timeout_s=5.0)

    assert int(second.split()[1]) == int(first.split()[1]) + 1
    assert f"{first}\n{second}\n" in terminal.read_text()


def test_what_is_written_into_rtt_comes_back_from_the_firmware(board: looper.Simulation) -> None:
    _needs(board, "rtt")
    terminal = board.rtt()

    terminal.write("hello\n")

    assert terminal.expect_line("hello", timeout_s=5.0) == "hello"
    with pytest.raises(looper.SimulationRefusedError, match="not a down channel"):
        board.rtt(2).write("x")
