"""What the port answers about a simulation's display chips (looper-srv#94).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. A board or a project's code alone refuses both.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.displays import DisplayEntry, DisplayFrame


class DisplayInspector(ABC):
    """``ObserveDisplays`` and ``ReadDisplay``."""

    @abstractmethod
    def observe_displays(self) -> tuple[DisplayEntry, ...]:
        """Every display of the simulation, in the order of ``[[devices]]``.

        Raises:
            SimulationRefusedError: If there is no simulation here.
        """

    @abstractmethod
    def read_display(self, name: str) -> DisplayFrame:
        """One display's picture now.

        Raises:
            SimulationRefusedError: If there is no display of that name, or
                its picture cannot be read; the message says why.
        """
