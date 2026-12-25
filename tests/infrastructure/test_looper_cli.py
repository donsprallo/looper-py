"""Starting looper-cli as a child, without looper-cli.

A stand-in written in Python plays looper-cli: it prints what looper-cli
prints and then waits for its standard input to close, or ends straight
away. What is pinned down is the part a test relies on: the command line,
the address read from the right line, and a stop that really stops.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

import looper
from looper import LooperCliError
from looper.infrastructure.looper_cli import LooperCliRun, RunCommand, address_in, program_of

STAND_IN = """
import sys
print("building ...", flush=True)
if sys.argv[1] == "fails":
    sys.exit(3)
print("listening on 127.0.0.1:50123", flush=True)
sys.stdin.read()
sys.exit(0)
"""


@pytest.fixture
def stand_in(tmp_path: Path) -> Path:
    script = tmp_path / "looper_cli_stand_in.py"
    script.write_text(STAND_IN)
    return script


def a_command(script: Path, behaviour: str) -> RunCommand:
    """A command that runs the stand-in, with `run` and its options after it."""
    return RunCommand(program=(sys.executable, str(script), behaviour))


def test_the_tool_is_asked_for_a_free_port_and_to_follow_its_parent() -> None:
    arguments = RunCommand(program=("looper-cli",), definition=Path("looper.toml")).arguments()

    assert arguments[:3] == ["looper-cli", "run", "looper.toml"]
    assert "--stop-on-stdin-close" in arguments
    assert arguments[arguments.index("--listen") + 1] == "127.0.0.1:0"


def test_a_virtual_clock_and_a_skipped_build_are_passed_on() -> None:
    arguments = RunCommand(program=("looper-cli",), virtual=True, build=False).arguments()

    assert "--virtual" in arguments
    assert "--no-build" in arguments


def test_only_the_instrumentation_that_differs_from_looper_toml_is_passed_on() -> None:
    fast = RunCommand(
        program=("looper-srv",), record_calls=False, profile=True, optimize="O2"
    ).arguments()
    unchanged = RunCommand(program=("looper-srv",)).arguments()

    assert [argument for argument in fast if argument not in unchanged] == [
        "--no-record-calls",
        "--profile",
        "--optimize=O2",
    ]


def test_the_counting_build_is_asked_for_by_name() -> None:
    assert "--counting" in RunCommand(program=("looper-srv",), counting=True).arguments()
    assert "--counting" not in RunCommand(program=("looper-srv",)).arguments()


def test_a_run_starts_fresh_or_keeps_its_state_in_a_directory_of_its_own(tmp_path: Path) -> None:
    fresh = RunCommand(program=("looper-srv",), state="fresh").arguments()
    kept = RunCommand(program=("looper-srv",), state=tmp_path / "fresh").arguments()
    defined = RunCommand(program=("looper-srv",)).arguments()

    assert "--fresh" in fresh
    assert f"--state-dir={(tmp_path / 'fresh').resolve()}" in kept
    assert "--fresh" not in kept
    assert not [
        argument for argument in defined if "state-dir" in argument or argument == "--fresh"
    ]


def test_keep_is_the_definition_s_state_and_any_other_word_is_refused() -> None:
    kept = RunCommand(program=("looper-srv",), state="keep").arguments()

    assert not [argument for argument in kept if "state-dir" in argument or argument == "--fresh"]
    for word in ["", "Fresh", "state"]:
        with pytest.raises(ValueError, match="a directory as a Path"):
            RunCommand(program=("looper-srv",), state=word).arguments()


def test_looper_srv_is_told_that_a_test_started_it() -> None:
    srv = RunCommand(program=("C:/tools/looper-srv.exe",)).arguments()

    assert srv[srv.index("--started-by") + 1] == "test"
    assert srv[srv.index("--owner-pid") + 1] == str(os.getpid())
    assert srv.index("--started-by") > srv.index("run")


def test_a_command_given_as_text_is_split_at_spaces() -> None:
    assert program_of("cargo run --manifest-path ../looper-srv/Cargo.toml --") == (
        "cargo",
        "run",
        "--manifest-path",
        "../looper-srv/Cargo.toml",
        "--",
    )


def test_the_address_is_read_from_the_line_that_announces_it() -> None:
    assert address_in("listening on 127.0.0.1:50123\n") == "127.0.0.1:50123"
    assert address_in("building ...") is None


def test_a_started_tool_names_its_address_and_stops_when_asked(stand_in: Path) -> None:
    started = LooperCliRun.start(a_command(stand_in, "serves"))

    assert started.address == "127.0.0.1:50123"
    assert started.stop() == 0


def test_a_tool_that_ends_before_serving_says_so(stand_in: Path) -> None:
    with pytest.raises(LooperCliError, match="exit 3"):
        LooperCliRun.start(a_command(stand_in, "fails"))


def test_a_tool_that_cannot_be_found_says_which() -> None:
    with pytest.raises(LooperCliError, match="no-such-looper-cli"):
        LooperCliRun.start(RunCommand(program=("no-such-looper-cli",)))


def test_the_old_name_of_the_error_is_the_same_error() -> None:
    assert LooperCliError is looper.ServerStartError
