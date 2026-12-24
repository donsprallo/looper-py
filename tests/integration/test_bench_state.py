"""Where the members of a bench keep their flash, run in looper-srv (looper-py#12).

Two copies of the reset firmware on one bench. Each writes its configuration
and a count of its boots to the flash at every start, so a state folder given
to `looper.run_bench` holds a ``flash.bin`` per member, and a second run finds
the configuration the first one laid down. The definitions keep nothing
themselves.

Needs a looper-docs checkout beside this one, a C compiler, and a debug
build of looper-srv that runs benches; skips without them.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path

import pytest

import looper
from server_under_test import FIXTURES, SRV_EXE, server_command

RESET_FIRMWARE = FIXTURES / "reset_firmware"
MEMBERS = ("left", "right")
#: In retained memory: how the firmware found its configuration at this start.
CONFIG_STATE = 8
CONFIG_NONE = 0
CONFIG_VALID = 1


@pytest.fixture
def bench_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A bench of two copies of the reset firmware, without a join."""
    if not (RESET_FIRMWARE / "looper.toml").is_file():
        pytest.skip(f"no fixture at {RESET_FIRMWARE}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    if not SRV_EXE.is_file():
        pytest.skip(f"no looper-srv at {SRV_EXE}")
    monkeypatch.setenv("LOOPER_DEV_EDITION", "pro")
    lines = [f'[bench]\nname = "py-state-{os.getpid()}"\n']
    for member in MEMBERS:
        shutil.copytree(
            RESET_FIRMWARE, tmp_path / member, ignore=shutil.ignore_patterns("build", ".looper")
        )
        lines.append(f'[[members]]\nname = "{member}"\nproject = "{member}/looper.toml"\n')
    path = tmp_path / "bench.toml"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def _config_states(bench_file: Path, *, build: bool, state: str | Path) -> list[int]:
    """How each member found its configuration, after a run on `state`."""
    with looper.run_bench(bench_file, server=server_command(), build=build, state=state) as bench:
        bench.advance(0.02)
        return [bench.member(member).retained().word(CONFIG_STATE) for member in MEMBERS]


def test_a_state_folder_keeps_every_member_s_flash_and_fresh_leaves_it_alone(
    bench_file: Path, tmp_path: Path
) -> None:
    folder = tmp_path / "state"

    first = _config_states(bench_file, build=True, state=folder)
    second = _config_states(bench_file, build=False, state=folder)
    kept = {member: (folder / member / "flash.bin").read_bytes() for member in MEMBERS}
    fresh = _config_states(bench_file, build=False, state="fresh")

    assert first == [CONFIG_NONE, CONFIG_NONE]
    assert second == [CONFIG_VALID, CONFIG_VALID]
    assert fresh == [CONFIG_NONE, CONFIG_NONE]
    assert {member: (folder / member / "flash.bin").read_bytes() for member in MEMBERS} == kept
