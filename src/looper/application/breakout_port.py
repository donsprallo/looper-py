"""What the port answers about breakouts: buses of the simulation opened on the host (free).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. A simulation answers; a project's code without one and a board
at a probe are refused with the server's sentence. Every kind is free, a
real COM port is Pro (`ProFeatureLockedError` with the server's sentence).
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.breakouts import Breakout, BreakoutKinds, BreakoutRequest, Breakouts


class BreakoutInspector(ABC):
    """The breakouts of the simulation, and opening, changing and closing one."""

    @abstractmethod
    def read_breakout_kinds(self, bus_id: int, uart_port: int) -> BreakoutKinds:
        """What one bus can be broken out as on the server's computer.

        Raises:
            SimulationRefusedError: If the bus cannot be broken out (SPI,
                I2C), or the server answers no breakouts here.
        """

    @abstractmethod
    def read_breakouts(self) -> Breakouts:
        """Every breakout, open, waiting or failed.

        Raises:
            SimulationRefusedError: If the server answers no breakouts here.
        """

    @abstractmethod
    def open_breakout(self, request: BreakoutRequest) -> Breakout:
        """Open a breakout; the view carries the server's notice.

        Raises:
            SimulationRefusedError: If the server refuses it; the message is
                its sentence.
        """

    @abstractmethod
    def change_breakout(self, request: BreakoutRequest) -> Breakout:
        """Open the breakout `request.breakout_id` again with other settings.

        Raises:
            SimulationRefusedError: If the server refuses it.
        """

    @abstractmethod
    def close_breakout(self, breakout_id: int) -> str:
        """Close a breakout; returns the server's notice.

        Raises:
            SimulationRefusedError: If the server refuses it, as for one the
                board code made.
        """
