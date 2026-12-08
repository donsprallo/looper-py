"""The command line of `looper-srv hardware`, and `attach_board` starting it (looper-srv#17)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

import looper
from looper.infrastructure.hardware_command import HardwareCommand

#: Plays a looper-srv that cannot reach the board: writes down how it was started and ends.
STAND_IN = """
import pathlib, sys
pathlib.Path(sys.argv[1]).write_text(" ".join(sys.argv[2:]))
print("No probe is connected.", file=sys.stderr)
sys.exit(1)
"""


def test_the_board_is_served_on_a_free_port_for_as_long_as_the_test_holds_it() -> None:
    arguments = HardwareCommand(program=("looper-srv",), definition=Path("looper.toml")).arguments()

    assert arguments[:3] == ["looper-srv", "hardware", "looper.toml"]
    assert arguments[arguments.index("--listen") + 1] == "127.0.0.1:0"
    assert "--stop-on-stdin-close" in arguments
    assert arguments[arguments.index("--started-by") + 1] == "test"
    assert "--probe" not in arguments
    assert "--flash" not in arguments


def test_a_probe_and_flashing_are_passed_on() -> None:
    arguments = HardwareCommand(program=("looper-srv",), probe="0483:3752", flash=True).arguments()

    assert arguments[1] == "hardware"
    assert arguments[arguments.index("--probe") + 1] == "0483:3752"
    assert "--flash" in arguments


def test_attach_board_starts_hardware_and_says_when_the_server_ended_before_serving(
    tmp_path: Path,
) -> None:
    script = tmp_path / "hardware_stand_in.py"
    script.write_text(STAND_IN)
    started_with = tmp_path / "arguments.txt"
    stand_in = [sys.executable, str(script), str(started_with)]

    with pytest.raises(looper.ServerStartError, match="stopped before it served"):
        looper.attach_board("board/looper.toml", probe="fake", flash=True, server=stand_in)

    arguments = started_with.read_text().split()
    assert arguments[:2] == ["hardware", str(Path("board/looper.toml"))]
    assert arguments[arguments.index("--probe") + 1] == "fake"
    assert "--flash" in arguments
