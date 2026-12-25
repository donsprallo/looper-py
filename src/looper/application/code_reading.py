"""Reading an answer about the project's code once every file is read.

The server indexes the project's code in the background, from the moment
it starts. Until every file is read, what it answers is partial -- and
partial in a way that matters to a test: a function that could be static, or
one never named, is only looked for at the end. A test that asserted on the
first answer would pass or fail by how fast the host indexes, so the reading
waits for the complete one.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Protocol

from looper.application.ports import ProFeatureLockedError, SimulationRefusedError

#: How long to wait between two looks at an analysis still under way.
POLL_SECONDS = 0.2

#: What a test is told when the server does not answer architecture questions.
NOT_SERVED = (
    "the server does not analyse the project's architecture ({reason}); "
    "it does when started by `looper-srv run` or `looper-srv inspect` from a "
    "looper.toml whose sources it can read"
)


class CodeView(Protocol):
    """An answer about the code, which knows whether every file was read for it."""

    @property
    def is_complete(self) -> bool:
        """Whether every file was read."""


def complete[View: CodeView](read: Callable[[], View], wait_seconds: float) -> View:
    """The answer once every file is read, or the partial one when time runs out.

    Raises:
        ProFeatureLockedError: Without a licence for the Architect.
        SimulationRefusedError: If the server does not analyse the project's code.
    """
    return until_complete(lambda: _read(read), wait_seconds)


def until_complete[View: CodeView](read: Callable[[], View], wait_seconds: float) -> View:
    """The same wait, with a refusal in the server's own words."""
    give_up_at = time.monotonic() + wait_seconds
    view = read()
    while not view.is_complete and time.monotonic() < give_up_at:
        time.sleep(POLL_SECONDS)
        view = read()
    return view


def _read[View: CodeView](read: Callable[[], View]) -> View:
    """One reading, with a refusal that says how to get an answer."""
    try:
        return read()
    except ProFeatureLockedError:
        raise
    except SimulationRefusedError as refusal:
        raise SimulationRefusedError(NOT_SERVED.format(reason=refusal)) from refusal
