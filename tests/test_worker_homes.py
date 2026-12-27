"""Which file a worker of a parallel run gets next."""

from __future__ import annotations

from collections import OrderedDict
from types import SimpleNamespace
from typing import Any

import pytest

from worker_homes import Homes, HomeScheduling


def _scheduling(homes: Homes) -> HomeScheduling:
    """The scheduling of a run with one worker."""
    config: Any = SimpleNamespace(getvalue={"tx": ["popen"], "maxprocesses": None}.get)
    return HomeScheduling(config, None, homes)


class _Worker:
    """A worker as the scheduling sees it: a name, and tests sent to it by number."""

    shutting_down = False

    def __init__(self, name: str) -> None:
        self.gateway = SimpleNamespace(id=name)
        self.sent: list[list[int]] = []

    def send_runtest_some(self, numbers: list[int]) -> None:
        self.sent.append(numbers)


@pytest.mark.parametrize(
    ("worker", "first"),
    [("gw0", "long"), ("gw1", "others"), ("gw2", "new")],
    ids=["its own, the longest first", "its own before a new one", "a new one before others'"],
)
def test_a_worker_gets_what_its_tree_has_built(worker: str, first: str) -> None:
    homes = {"short": ("gw0", 1.0), "long": ("gw0", 9.0), "others": ("gw1", 5.0)}
    scheduling = _scheduling(homes)
    tests = {
        group: f"test.py::test_{group}@{group}" for group in ("new", "others", "short", "long")
    }
    scheduling.workqueue = OrderedDict((group, {test: False}) for group, test in tests.items())
    node: Any = _Worker(worker)
    scheduling.registered_collections[node] = list(tests.values())

    scheduling._assign_work_unit(node)

    assert node.sent == [[list(tests).index(first)]]


def test_the_note_keeps_what_did_not_run_this_time() -> None:
    scheduling = _scheduling({"a": ("gw0", 1.0), "b": ("gw1", 2.0)})
    scheduling.workers["b"] = "gw3"
    scheduling.seconds["b"] = 4.04

    assert scheduling.noted() == {"a": ("gw0", 1.0), "b": ("gw3", 4.0)}
