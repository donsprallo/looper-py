"""Debugging a board at a probe from a test (board debugging, looper-srv#17).

`registers` also answers in a simulation, for its simulated chips (circuit
simulation, stage F).

A mixin of `Simulation`, so that both files stay readable. A `Simulation`
from `looper.attach_board` is a board rather than a simulation: its
watches are read and written through the probe, and these say what its core
does. On a simulation the server refuses them with its sentence.
"""

from __future__ import annotations

from looper.application.event_stream import EventStream
from looper.application.ports import Inspector
from looper.application.registers import Registers
from looper.application.rtt import RttChannel
from looper.domain.model.target import Target


class BoardDebugging:
    """The core of the board at the probe, its peripheral registers, and RTT."""

    _inspector: Inspector
    _events: EventStream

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
        """The registers from SVD files, to be read by name: a board's, or a simulation's chips'.

        On a board, ``board.registers().read("GPIOA.IDR").field("IDR5").value``
        is the level at PA5. Without ``[target] svd`` the map is empty and
        `unavailable_text` says how to name one; a read then raises with it.

        In a simulation every chip with a register file is a peripheral
        (``MCP23008``, ``U3 MCP23017``): ``sim.registers().read("MCP23008.OLAT")``
        peeks at its latch, ``history`` says who accessed a register and from
        which line, and ``poke`` writes one as an injected fault.

        Raises:
            SimulationRefusedError: If there is neither a board nor a
                simulation with chips (a project's code alone).
            ProFeatureLockedError: If the licence does not unlock hardware.
        """
        return Registers(self._inspector, self._inspector.describe_registers())

    def rtt(self, channel: int = 0) -> RttChannel:
        r"""The firmware's RTT channel of that number: its output read, input written.

        ``board.rtt().expect_line(r"tick \d+", timeout_s=2.0)`` waits for the
        firmware's ``printf``; ``board.rtt().write("reset\n")`` types into
        its down channel. The control block need not be found yet: the
        server searches the RAM for it while the board runs.

        Raises:
            SimulationRefusedError: If this is a simulation, not a board;
                there the firmware's output is on its UART.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """
        self._inspector.read_rtt()
        return RttChannel(self._inspector, self._events, channel)
