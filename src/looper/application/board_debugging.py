"""Debugging a board at a probe from a test (board debugging, looper-srv#17).

A mixin of `Simulation`, so that both files stay readable. A `Simulation`
from `looper.attach_board` is a board rather than a simulation: its
watches are read and written through the probe, and these say what its core
does. On a simulation the server refuses them with its sentence.
"""

from __future__ import annotations

from looper.application.ports import Inspector
from looper.application.registers import Registers
from looper.domain.model.target import Target


class BoardDebugging:
    """The core of the board at the probe, and its peripheral registers."""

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

    def registers(self) -> Registers:
        """The chip's peripheral registers from its SVD file, to be read by name.

        ``board.registers().read("GPIOA.IDR").field("IDR5").value`` is the
        level at PA5. Without ``[target] svd`` the map is empty and
        `unavailable_text` says how to name one; a read then raises with it.

        Raises:
            SimulationRefusedError: If this is a simulation, not a board.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """
        return Registers(self._inspector, self._inspector.describe_registers())
