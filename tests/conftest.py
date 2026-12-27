"""How the suite is spread over the workers of a parallel run (``pytest -n``).

The tests of a file share a simulation, so a file stays in one worker. A test
that measures real time is marked ``alone``: ``tests/in_parallel.py`` runs it
after the workers are done.
"""

from __future__ import annotations

import pytest

from worker_homes import pytest_sessionfinish, pytest_xdist_make_scheduler  # noqa: F401 - hooks

#: Files, and single tests of a file, that need a quiet machine, and why.
ALONE = {
    "test_pacing.py": "compares simulated with real time",
    "test_blinky.py::test_the_profile_ranks_the_application_step_heaviest_of_the_firmware": (
        "ranks functions by the processor time they took"
    ),
}


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Keep each file in one worker, and mark what must run alone."""
    for item in items:
        item.add_marker(pytest.mark.xdist_group(item.path.stem))
        if item.path.name in ALONE or f"{item.path.name}::{item.name}" in ALONE:
            item.add_marker(pytest.mark.alone)
