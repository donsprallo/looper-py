"""The server the integration tests start: looper-srv.

looper-srv has replaced looper-core (M10); core is no longer started from
here, not even as a reference. The tests start the looper-srv of
``LOOPER_SRV_EXE``, by default the debug build in a looper-srv checkout
beside this one. The fixtures are the test firmware in ``fixtures/`` of the
looper-docs checkout beside this one (``LOOPER_FIXTURES`` points elsewhere).
"""

from __future__ import annotations

import os
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import looper
from fixture_lock import simulation_of
from worker_tree import own_docs

PROJECT_ROOT = Path(__file__).resolve().parents[1]

_SHARED_FIXTURES = Path(
    os.environ.get("LOOPER_FIXTURES", PROJECT_ROOT.parent / "looper-docs" / "fixtures")
)
#: The test firmware, kept in looper-docs; a worker of a parallel run has a copy of its own.
FIXTURES = own_docs(_SHARED_FIXTURES.parent) / _SHARED_FIXTURES.name

#: The looper-srv executable the tests start.
SRV_EXE = Path(
    os.environ.get(
        "LOOPER_SRV_EXE",
        PROJECT_ROOT.parent / "looper-srv" / "target" / "debug" / "looper-srv.exe",
    )
)


def server_command() -> tuple[str, ...]:
    """The program that starts the server under test."""
    return (str(SRV_EXE),)


@contextmanager
def run_alone(definition: Path, **options: Any) -> Iterator[looper.Simulation]:
    """``looper.run`` on the server under test, with the fixture's lock held while it runs.

    A fixture runs one simulation at a time: srv refuses a second ``run`` of
    a fixture another server on this PC still runs (exit code 4), and its
    conformance suite, or another test run, may be running blinky right now.
    Without the lock a whole module failed in its setup (13 errors in
    test_blinky.py once); with it, the module waits for its turn.
    """
    with (
        simulation_of(definition),
        looper.run(definition, server=server_command(), **options) as started,
    ):
        yield started
