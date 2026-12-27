"""A tree of its own for every worker of a parallel run (``pytest -n``).

looper-srv builds and runs a project in the project's own ``build`` folder, so
two workers on one fixture would wait for each other or overwrite each other's
files. Each worker therefore works in a copy of looper-docs, laid out like the
real neighbourhood, because some projects name what lies beside looper-docs
(``../../../looper-chips``)::

    <trees>/<this checkout>/gw0/looper-docs/{examples,fixtures,docs,...}
                               /looper-chips    -> the real checkout
                               /looper-freertos -> the real checkout

The trees stay when the run ends: the next run copies only what changed and
finds every build it left. They lie in ``looper-test-trees`` of the temporary
folder (``LOOPER_TEST_TREES`` names another) and may be removed at any time.
Without workers nothing is copied: a serial run uses looper-docs itself.

looper-py, looper-srv (``conformance/``) and looper-docs hold the same copy of
this file; change all three.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterator
from pathlib import Path

#: What a tree finds beside its looper-docs, where the real one has it.
NEIGHBOURS = (
    "FreeRTOS-Kernel",
    "looper-chips",
    "looper-freertos",
    "looper-models",
    "looper-py",
    "looper-rt",
    "looper-rt-sdk",
    "looper-srv",
)
#: Folders that are made, not written: never copied, and kept in a tree.
MADE = {"build", "_build", ".looper", ".hypothesis", "__pycache__", ".pytest_cache", ".ruff_cache"}
#: Folders of a checkout that no project needs.
UNUSED = {".git", ".venv", ".idea"}


def own_docs(docs: Path) -> Path:
    """The looper-docs this process works in: ``docs`` itself, or its worker's copy."""
    place = worker_place()
    if place is None or not docs.is_dir():
        return docs
    copy = place / "looper-docs"
    copy.mkdir(parents=True, exist_ok=True)
    _mirror(docs, copy)
    for name in NEIGHBOURS:
        _link_neighbour(name, docs, place)
    # Servers of other workers are no neighbours on a bench, nor in a list of servers.
    os.environ["LOOPER_SERVERS_DIR"] = str(place / "servers")
    os.environ["LOOPER_STATE_DIR"] = str(place / "state")
    return copy


def worker_place() -> Path | None:
    """The folder of the worker this process is, kept between runs; none in a serial run."""
    worker = os.environ.get("PYTEST_XDIST_WORKER")
    return None if worker is None else checkout_trees() / worker


def checkout_trees() -> Path:
    """The trees of this checkout, apart from those of its git worktrees."""
    here = Path(__file__).resolve().parent
    checkout = next((one for one in (here, *here.parents) if (one / ".git").exists()), here)
    digest = hashlib.sha256(str(checkout).casefold().encode()).hexdigest()[:8]
    named = os.environ.get("LOOPER_TEST_TREES")
    trees = Path(named) if named else Path(tempfile.gettempdir()) / "looper-test-trees"
    return trees.resolve() / f"{checkout.name}-{digest}"


def _mirror(source: Path, copy: Path) -> None:
    """Make ``copy`` hold the files of ``source``, touching only what differs.

    A file keeps its time stamp, by which looper-srv knows that it need not
    compile it again.
    """
    wanted = set(_files(source))
    for path in wanted:
        if _differ(source / path, copy / path):
            (copy / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source / path, copy / path)
    for path in set(_files(copy)) - wanted:
        (copy / path).unlink()


def _files(root: Path) -> Iterator[Path]:
    """Every file below ``root`` that somebody wrote, relative to it."""
    for folder, folders, names in os.walk(root):
        folders[:] = [one for one in folders if one not in MADE and one not in UNUSED]
        here = Path(folder).relative_to(root)
        yield from (here / name for name in names if name != ".git")


def _differ(source: Path, copy: Path) -> bool:
    """Whether the copy is missing or not of the source's size and time."""
    if not copy.is_file():
        return True
    original, copied = source.stat(), copy.stat()
    return (original.st_size, original.st_mtime_ns) != (copied.st_size, copied.st_mtime_ns)


def _link_neighbour(name: str, docs: Path, place: Path) -> None:
    """Lay a checkout beside the tree's looper-docs, if there is one to lay there."""
    target = _neighbour(name, docs)
    link = place / name
    if target is None or (link.exists() and link.samefile(target)):
        return
    if os.path.lexists(link):
        link.unlink()
    if sys.platform != "win32":
        link.symlink_to(target, target_is_directory=True)
        return
    # A junction, which needs no administrator as a symbolic link would.
    command = ["cmd", "/c", "mklink", "/J", str(link), str(target)]
    subprocess.run(command, check=True, capture_output=True)


def _neighbour(name: str, docs: Path) -> Path | None:
    """The checkout ``name`` beside looper-docs, or beside the one a git worktree belongs to."""
    beside = [docs.parent]
    git = docs / ".git"
    if git.is_file():
        # "gitdir: <main checkout>/.git/worktrees/<name>"
        beside.append(Path(git.read_text(encoding="utf-8").split(":", 1)[1].strip()).parents[3])
    return next((one / name for one in beside if (one / name).is_dir()), None)
