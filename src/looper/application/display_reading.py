"""A simulation's displays from a test (looper-srv#94).

A mixin of `Simulation`, so that both files stay readable.
"""

from __future__ import annotations

from looper.application.ports import Inspector
from looper.domain.model.displays import DisplayEntry, DisplayFrame


class DisplayReading:
    """The display chips of ``[[devices]]`` and what they show."""

    _inspector: Inspector

    def displays(self) -> tuple[DisplayEntry, ...]:
        """Every display of the simulation, each with its size or why it cannot be read.

        Raises:
            SimulationRefusedError: If this is not a simulation.
        """
        return self._inspector.observe_displays()

    def display(self, name: str) -> DisplayFrame:
        """The picture of the display ``[[devices]]`` calls `name`, as its glass shows it now.

        ``sim.display("oled").pixel(0, 0)`` is the top left pixel;
        ``.text()`` is the picture as lines of ``#`` and ``.``.

        Raises:
            SimulationRefusedError: If there is no display of that name (the
                message names those there are), or its picture cannot be read.
        """
        return self._inspector.read_display(name)
