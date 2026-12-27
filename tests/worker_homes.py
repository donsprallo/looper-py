"""Which worker of a parallel run gets which file: the one that had it last time.

A worker keeps the builds of what it ran in its own tree (``worker_tree.py``).
pytest-xdist gives a file to whichever worker is free, so in the next run most
files would meet a tree that has not built their firmware yet. This keeps a
note of the last run beside the trees: a worker takes its own files first, the
longest one first, then files nobody had, and only then helps the others.

looper-py, looper-srv (``conformance/``) and looper-docs hold the same copy of
this file; change all three.
"""

from __future__ import annotations

import json
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

import pytest
from xdist.scheduler import LoadGroupScheduling

from worker_tree import checkout_trees

#: By file (or by test, where a file is spread): its worker, and how long it took.
Homes = dict[str, tuple[str, float]]


class HomeScheduling(LoadGroupScheduling):
    """pytest-xdist's scheduling by group, except for which group a worker gets next."""

    def __init__(self, config: pytest.Config, log: Any, homes: Homes) -> None:
        super().__init__(config, log)
        self.homes = homes
        self.workers: dict[str, str] = {}
        self.seconds: defaultdict[str, float] = defaultdict(float)
        self._done_at: defaultdict[Any, float] = defaultdict(time.monotonic)

    def _assign_work_unit(self, node: Any) -> None:
        """Give the worker the group that suits it best, not the first one waiting."""
        best = min(self.workqueue, key=lambda group: self._rank(group, node.gateway.id))
        self.workqueue.move_to_end(best, last=False)
        self._done_at[node]  # its clock runs from its first work on
        super()._assign_work_unit(node)

    def _rank(self, group: str, worker: str) -> tuple[int, float]:
        """Its own groups first, then new ones, then the others'; the longest first."""
        if group not in self.homes:
            return (1, 0.0)
        home, seconds = self.homes[group]
        return (0 if home == worker else 2, -seconds)

    def mark_test_complete(self, node: Any, item_index: int, duration: float = 0) -> None:
        """Note who ran the test and how long it took, its fixtures included."""
        group = self._split_scope(self.registered_collections[node][item_index])
        now = time.monotonic()
        self.seconds[group] += now - self._done_at[node]
        self._done_at[node] = now
        self.workers[group] = node.gateway.id
        super().mark_test_complete(node, item_index, duration)

    def noted(self) -> Homes:
        """The homes for the next run: this run's, and the earlier ones of what did not run."""
        ran = {one: (worker, round(self.seconds[one], 1)) for one, worker in self.workers.items()}
        return {**self.homes, **ran}


_SCHEDULING = pytest.StashKey[HomeScheduling]()


def _note() -> Path:
    return checkout_trees() / "homes.json"


def _noted_homes() -> Homes:
    """What the last run noted; nothing when there was none, or its note is unreadable."""
    try:
        noted = json.loads(_note().read_text(encoding="utf-8"))
        return {group: (str(worker), float(seconds)) for group, (worker, seconds) in noted.items()}
    except (OSError, ValueError, TypeError, AttributeError):
        return {}


def pytest_xdist_make_scheduler(config: pytest.Config, log: Any) -> HomeScheduling | None:
    """The scheduling above for ``--dist loadgroup``; any other is pytest-xdist's own."""
    if config.getvalue("dist") != "loadgroup":
        return None
    config.stash[_SCHEDULING] = HomeScheduling(config, log, _noted_homes())
    return config.stash[_SCHEDULING]


def pytest_sessionfinish(session: pytest.Session) -> None:
    """Keep the note for the next run."""
    scheduling = session.config.stash.get(_SCHEDULING, None)
    if scheduling is None or not scheduling.workers:
        return
    _note().parent.mkdir(parents=True, exist_ok=True)
    _note().write_text(json.dumps(scheduling.noted(), indent=1), encoding="utf-8")
