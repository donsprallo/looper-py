"""Debugging a board at a probe from a test (board debugging, looper-srv#17).

A mixin of `Simulation`, so that both files stay readable. A `Simulation`
from `looper.attach_board` is a board rather than a simulation: its
watches are read and written through the probe, and these say what its core
does. On a simulation the server refuses them with its sentence.
"""

from __future__ import annotations

from looper.application.ports import Inspector
from looper.domain.model.target import Target


class BoardDebugging:
    """The core of the board at the probe."""

    _inspector: Inspector

    def target(self) -> Target:
        """The chip and what its core does now: runs, stands and where, or is gone.

        ``board.target().core_state == "running"`` is what a HIL test
        checks after flashing; a board that is not attached says why in
        `problem_text`.

        Raises:
            SimulationRefusedError: If this is a simulation, not a board.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """
        return self._inspector.read_target()
