"""The tree of looper-docs each worker of a parallel run works in."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from worker_tree import own_docs


@pytest.fixture
def docs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A looper-docs with one project and looper-chips beside it, seen from worker gw7."""
    project = tmp_path / "git" / "looper-docs" / "examples" / "blinky"
    project.mkdir(parents=True)
    (project / "main.c").write_text("int main(void);")
    (tmp_path / "git" / "looper-chips").mkdir()
    (tmp_path / "git" / "looper-chips" / "chip.toml").write_text("name = 1")
    monkeypatch.setenv("LOOPER_TEST_TREES", str(tmp_path / "trees"))
    monkeypatch.setenv("PYTEST_XDIST_WORKER", "gw7")
    monkeypatch.setenv("LOOPER_SERVERS_DIR", "of everybody")
    monkeypatch.setenv("LOOPER_STATE_DIR", "of everybody")
    return tmp_path / "git" / "looper-docs"


def test_a_serial_run_uses_looper_docs_itself(docs: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYTEST_XDIST_WORKER")

    assert own_docs(docs) == docs
    assert os.environ["LOOPER_SERVERS_DIR"] == "of everybody"


def test_a_worker_gets_a_copy_with_the_neighbours_and_folders_of_its_own(docs: Path) -> None:
    copy = own_docs(docs)

    assert copy.parent.name == "gw7"
    assert (copy / "examples" / "blinky" / "main.c").read_text() == "int main(void);"
    assert (copy / "examples" / ".." / ".." / "looper-chips" / "chip.toml").is_file()
    assert os.environ["LOOPER_SERVERS_DIR"] == str(copy.parent / "servers")
    assert os.environ["LOOPER_STATE_DIR"] == str(copy.parent / "state")


def test_the_next_run_takes_over_what_changed_and_keeps_the_builds(docs: Path) -> None:
    source = docs / "examples" / "blinky"
    copied = own_docs(docs) / "examples" / "blinky"
    (copied / "build").mkdir()
    (copied / "build" / "main.o").write_text("compiled")
    (copied / "left-by-a-test.txt").write_text("stray")
    (copied / "main.c").write_text("changed by a test")
    (source / "app.c").write_text("int app;")

    own_docs(docs)

    assert sorted(one.name for one in copied.iterdir()) == ["app.c", "build", "main.c"]
    assert (copied / "main.c").read_text() == "int main(void);"
    assert (copied / "main.c").stat().st_mtime_ns == (source / "main.c").stat().st_mtime_ns
    assert (copied / "build" / "main.o").read_text() == "compiled"


def test_a_git_worktree_takes_the_neighbours_of_its_main_checkout(docs: Path) -> None:
    worktree = docs.parent.parent / "elsewhere" / "docs-of-a-branch"
    worktree.mkdir(parents=True)
    git = docs / ".git" / "worktrees" / "docs-of-a-branch"
    (worktree / ".git").write_text(f"gitdir: {git.as_posix()}\n")

    copy = own_docs(worktree)

    assert (copy.parent / "looper-chips" / "chip.toml").is_file()
    assert not (copy / ".git").exists()
