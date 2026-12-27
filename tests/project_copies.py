"""Copies of a project for a test to change, built quickly in a parallel run.

A test that changes a project builds a copy of it. The first build of a copy
compiles all of looper-rt, about 250 files, which keeps every core busy for
some ten seconds, so workers gain nothing from each other. In a worker the copy
of a test therefore lies where it lay in the last run, and the compiled objects
of that run stay. Everything else is as in a new copy: no executable, no saved
state, nothing generated. looper-srv takes an object only when its command and
the size and time of every file it was made from are the same.

looper-py, looper-srv (``conformance/``) and looper-docs hold the same copy of
this file; change all three.
"""

from __future__ import annotations

import os
import shutil
import stat
from pathlib import Path

from worker_tree import worker_place

#: What is made in a project and never belongs to a copy.
MADE = shutil.ignore_patterns("build", ".looper", ".hypothesis", "__pycache__", ".pytest_cache")


def project_copy(source: Path, target: Path) -> Path:
    """Copy a project without its build to ``target``, a folder in the test's ``tmp_path``.

    Returns where the copy is: in a worker of a parallel run it is not at
    ``target`` but in the worker's own place, named after it.
    """
    place = worker_place()
    if place is not None:
        target = place / "copies" / target.parent.name / target.name
        _empty_but_for_objects(target)
    shutil.copytree(source, target, ignore=MADE, dirs_exist_ok=place is not None)
    return target


def _empty_but_for_objects(copy: Path) -> None:
    """Remove what an earlier test left in the copy, except for what looper-srv compiled."""
    for folder, _, names in os.walk(copy, topdown=False):
        parts = Path(folder).relative_to(copy).parts
        if "build" in parts and "objects" in parts:
            continue
        for name in names:
            path = Path(folder, name)
            path.chmod(stat.S_IWRITE | stat.S_IREAD)
            path.unlink()
        if not any(os.scandir(folder)):
            Path(folder).rmdir()
