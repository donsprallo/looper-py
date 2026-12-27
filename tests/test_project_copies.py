"""The copy of a project a test changes: where it lies, and what of an earlier run stays in it."""

from __future__ import annotations

from pathlib import Path

import pytest

from project_copies import project_copy


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """A project that was built and run where it stands."""
    folder = tmp_path / "blinky"
    (folder / "src").mkdir(parents=True)
    (folder / "src" / "main.c").write_text("int main(void);")
    (folder / "build").mkdir()
    (folder / "build" / "blinky.exe").write_text("program")
    return folder


def test_a_serial_run_copies_to_where_the_test_says(
    project: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("PYTEST_XDIST_WORKER", raising=False)

    copy = project_copy(project, tmp_path / "one" / "blinky")

    assert copy == tmp_path / "one" / "blinky"
    assert _files(copy) == ["src/main.c"]


def test_a_worker_keeps_the_compiled_objects_of_the_last_run_and_nothing_else(
    project: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("LOOPER_TEST_TREES", str(tmp_path / "trees"))
    monkeypatch.setenv("PYTEST_XDIST_WORKER", "gw7")
    first = project_copy(project, tmp_path / "test_one0" / "blinky")
    for made in ("build/objects/rt/main.o", "build/blinky.exe", ".looper/state", "src/new.c"):
        (first / made).parent.mkdir(parents=True, exist_ok=True)
        (first / made).write_text("made by a test")
    (first / "src" / "main.c").write_text("changed by a test")

    again = project_copy(project, tmp_path / "test_one0" / "blinky")

    assert again == first
    assert _files(again) == ["build/objects/rt/main.o", "src/main.c"]
    assert (again / "src" / "main.c").read_text() == "int main(void);"


def _files(folder: Path) -> list[str]:
    return sorted(one.relative_to(folder).as_posix() for one in folder.rglob("*") if one.is_file())
