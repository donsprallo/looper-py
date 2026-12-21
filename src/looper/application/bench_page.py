"""A simulation's bench as one page, and changing it (Pro, bench stage 2, L2-5).

A mixin of `Simulation`, so that both files stay readable. The server that
answers puts the whole bench together and checks every change; the leader
carries it out. This only asks.
"""

from __future__ import annotations

from looper.application.arguments import whole_number
from looper.application.ports import Inspector
from looper.domain.model.bench import BenchMode, BenchState
from looper.domain.model.bench_board import BenchBoard


class BenchPage:
    """The Bench page of one simulation, and the changes it offers."""

    _inspector: Inspector

    def bench_board(self) -> BenchBoard:
        """Every device of the bench as a card, each join as a rail, every wire.

        ``board.card("gateway").state_text`` is ``runs``,
        ``board.rail("CAN1").taps`` one per device on it. Off a bench,
        ``board.on_bench`` is false and ``board.empty_text`` says why.

        Raises:
            ProFeatureLockedError: In the free download; the message is its sentence.
            SimulationRefusedError: If the server answers no bench here.
        """
        return self._inspector.read_bench_board()

    def change_bench(
        self,
        *,
        wire: str | None = None,
        delay_us: int = 0,
        mode: BenchMode | str | None = None,
        quantum_us: int = 0,
    ) -> BenchState:
        """Give `wire` a new delay, or run the bench exact or loose, from the next barrier on.

        ``sim.change_bench(wire="HEAT_IGN", delay_us=80)``; the server's texts
        follow within a look or two, ``bench_board().wires`` says ``+80 µs``
        then. ``sim.change_bench(mode="loose", quantum_us=1000)`` lets the
        bench step a millisecond at a time: what should land inside a step
        lands at its end, and ``Exchange.late_us`` says by how much;
        ``mode="exact"`` goes back. Neither restarts the bench.

        Raises:
            ProFeatureLockedError: In the free download.
            SimulationRefusedError: If the bench has no such wire, the delay is
                under 2 µs, or the quantum is outside 50 µs to 100 ms; the
                message is the server's sentence.
            ValueError: If neither or both of `wire` and `mode` are given.
        """
        if (wire is None) == (mode is None):
            raise ValueError("give a wire and its delay_us, or a mode")
        if mode is not None:
            return self._inspector.change_bench_mode(
                BenchMode(mode), whole_number("quantum_us", quantum_us)
            )
        return self._inspector.change_bench(str(wire), delay_us=whole_number("delay_us", delay_us))

    def remove_from_bench(self, join: str) -> BenchState:
        """Remove the join or wire `join`; the bench restarts at 0 s, and the last one gone ends it.

        Answers at once; the devices restart after it.

        Raises:
            ProFeatureLockedError: In the free download.
            SimulationRefusedError: If the bench has no such join or wire.
        """
        return self._inspector.change_bench(join, remove=True)
