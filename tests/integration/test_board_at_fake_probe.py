"""A board attached to from a test, at the fake probe of a debug looper-srv (looper-srv#17).

`looper.attach_board` starts ``looper-srv hardware --probe fake`` for the
debug firmware of looper-srv (``tests/fixtures/nucleo_debug``). The fake
probe exists only in a debug build with looper Pro compiled in; the
development edition (``LOOPER_DEV_EDITION=pro``) unlocks it without a
licence file. Skips when there is no such looper-srv checkout beside this
one, or its build lacks what a test asks for.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest

import looper
from server_under_test import SRV_EXE, server_command

#: The debug firmware's definition, in the looper-srv checkout the server comes from.
DEFINITION = SRV_EXE.parents[2] / "tests" / "fixtures" / "nucleo_debug" / "looper.toml"


def _attached(definition: Path) -> looper.Simulation:
    """The fake board, or a skip when this looper-srv has no fake probe."""
    try:
        return looper.attach_board(definition, probe="fake", server=server_command())
    except looper.ServerStartError as error:
        pytest.skip(f"this looper-srv serves no fake board: {error}")


@pytest.fixture
def board(monkeypatch: pytest.MonkeyPatch) -> Iterator[looper.Simulation]:
    """The fake board of the debug firmware, licensed by the development edition."""
    if not SRV_EXE.is_file() or not DEFINITION.is_file():
        pytest.skip(f"no looper-srv debug build with {DEFINITION}")
    monkeypatch.setenv("LOOPER_DEV_EDITION", "pro")
    monkeypatch.delenv("LOOPER_LICENSE", raising=False)
    with _attached(DEFINITION) as attached:
        yield attached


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
