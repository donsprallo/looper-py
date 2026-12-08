"""The device from the files, without a simulation: `looper-srv inspect` (stage 2, DS1).

blinky's looper.toml names no ``[[devices]]``: the board says so, it comes
from the files alone, and no port of it can be driven. Needs a looper-docs
checkout beside this one and a looper-srv that reads the board from the
files; skips without them.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

import pytest

import looper
from looper.infrastructure.looper_cli import LISTEN_ANYWHERE_LOCAL, LooperCliRun, RunCommand
from server_under_test import FIXTURES, SRV_EXE, server_command

DEFINITION = FIXTURES / "blinky" / "looper.toml"


@dataclass(frozen=True)
class InspectCommand(RunCommand):
    """``looper-srv inspect``: the project's code, without a simulation."""

    def arguments(self) -> list[str]:
        """The whole command line."""
        return [
            *self.program,
            "inspect",
            str(self.definition),
            "--listen",
            LISTEN_ANYWHERE_LOCAL,
            "--stop-on-stdin-close",
        ]


@pytest.fixture(scope="module")
def inspected() -> Iterator[looper.Simulation]:
    """The code of blinky, served without a simulation and attached to."""
    if not DEFINITION.is_file() or not SRV_EXE.is_file():
        pytest.skip(f"no fixture at {DEFINITION} or no looper-srv at {SRV_EXE}")
    process = LooperCliRun.start(InspectCommand(program=server_command(), definition=DEFINITION))
    simulation = looper.connect(process.address)
    try:
        if "board" not in simulation.description.capabilities:
            pytest.skip("the server reads no board from the files")
        yield simulation
    finally:
        simulation.close()
        process.stop()


def test_without_a_simulation_the_board_comes_from_the_files(
    inspected: looper.Simulation,
) -> None:
    board = inspected.board()

    assert board.source == looper.BoardSource.FILES
    assert board.source_text.startswith("From the files:")
    assert board.empty_text.startswith("looper.toml names no [[devices]]")
    assert not any(port.graph_can_drive for port in board.ports)
    assert board.parts == ()
