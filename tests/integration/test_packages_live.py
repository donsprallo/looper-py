"""The packages of a project, and a lock that goes stale while it runs (looper-srv#99).

The project is a copy of looper-docs' gateway with a package in a folder
beside it, so nothing is fetched and no repository is needed.
"""

from __future__ import annotations

import shutil
import subprocess
from collections.abc import Iterator
from pathlib import Path

import pytest

import looper
from project_copies import project_copy
from server_under_test import FIXTURES, SRV_EXE, server_command

GATEWAY = FIXTURES / "gateway"
MANIFEST = """[package]
name = "notes"
version = "0.1.0"
contract = 1

[provides]
"""


def _deps_update(project: Path) -> subprocess.CompletedProcess[str]:
    """Write looper.lock anew, as its reader would on the command line."""
    return subprocess.run(  # noqa: S603
        [str(SRV_EXE), "deps", "update"],
        cwd=project,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
        timeout=120,
    )


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The gateway with one package, its lock written."""
    if not GATEWAY.is_dir():
        pytest.skip(f"no fixture at {GATEWAY}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    monkeypatch.setenv("LOOPER_PACKAGE_CACHE", str(tmp_path / "cache"))
    copied = project_copy(GATEWAY, tmp_path / "gateway")
    notes = copied.parent / "notes"
    for left_by_the_last_run in (notes, copied.parent / "remarks"):
        shutil.rmtree(left_by_the_last_run, ignore_errors=True)
    notes.mkdir()
    (notes / "looper-package.toml").write_text(MANIFEST, encoding="utf-8")
    _depend(copied, 'notes = { path = "../notes" }')
    updated = _deps_update(copied)
    if "unrecognized subcommand" in updated.stderr:
        pytest.skip("this looper-srv has no packages")
    assert updated.returncode == 0, updated.stdout + updated.stderr
    return copied


def _depend(project: Path, entries: str) -> None:
    definition = project / "looper.toml"
    before = definition.read_text(encoding="utf-8").partition("\n[dependencies]")[0]
    definition.write_text(f"{before}\n[dependencies]\n{entries}\n", encoding="utf-8")


@pytest.fixture
def simulation(project: Path) -> Iterator[looper.Simulation]:
    with looper.run(project / "looper.toml", virtual=True, server=server_command()) as started:
        if "packages" not in started.description.capabilities:
            pytest.skip("this looper-srv lists no packages")
        yield started


def test_the_packages_are_listed_and_fit(simulation: looper.Simulation) -> None:
    packages = simulation.packages()

    assert (packages.state, packages.problem, packages.command) == ("fits", "", "")
    notes = packages.named("notes")
    assert (notes.version, notes.commit, notes.is_direct) == ("local", "", True)
    assert notes.place == "../notes"


def test_a_stale_lock_stops_a_rebuild_with_its_command(
    simulation: looper.Simulation, project: Path
) -> None:
    (project.parent / "notes").rename(project.parent / "remarks")
    _depend(project, 'notes = { path = "../remarks" }')

    stale = simulation.packages()
    with pytest.raises(looper.RebuildFailedError) as failed:
        simulation.restart(rebuild=True)

    assert (stale.state, stale.command) == ("lock_stale", "looper-srv deps update")
    assert failed.value.command == stale.command
    assert stale.problem in str(failed.value)
    simulation.advance(0.01)
