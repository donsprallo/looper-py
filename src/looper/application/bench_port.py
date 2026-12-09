"""What the port answers about a bench of devices with joined buses (Pro).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. A simulation answers; a project's code without one and a board
at a probe are refused with the server's sentence, the free download with
`ProFeatureLockedError` and its sentence.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.bench import BenchMode, BenchState, JoinCandidates, JoinPorts
from looper.domain.model.bench_board import BenchBoard


class BenchInspector(ABC):
    """The bench this simulation is on, and joining or leaving one."""

    @abstractmethod
    def read_bench(self) -> BenchState:
        """The bench as this server sees it.

        Raises:
            SimulationRefusedError: If the server answers no bench here.
        """

    @abstractmethod
    def read_join_candidates(self, bus_id: int, ports: JoinPorts) -> JoinCandidates:
        """The other servers on this PC this device's bus could be joined with.

        `ports` says the bus's kind and, on a UART, this device's port; for
        a wire (kind PIN) this device's pin and the delay, `bus_id` then 0.

        Raises:
            SimulationRefusedError: If the server answers no bench here.
        """

    @abstractmethod
    def join_bus(
        self, bus_id: int, peer_instance_id: str, peer_bus_id: int, ports: JoinPorts
    ) -> BenchState:
        """Join this device's bus with another server's; answers at once with phase JOINING.

        `ports` says the bus's kind and, on a UART, both ports; for a wire
        (kind PIN) both pins and the delay, both bus ids then 0.

        Raises:
            SimulationRefusedError: If the join cannot be carried out; the
                message is the server's sentence.
        """

    @abstractmethod
    def leave_bench(self) -> BenchState:
        """Leave the bench; answers at once with phase LEAVING.

        Raises:
            SimulationRefusedError: If this server is on no bench.
        """

    @abstractmethod
    def read_bench_board(self) -> BenchBoard:
        """The Bench page: every device, join and wire of the bench (bench stage 2, L2-5).

        Raises:
            SimulationRefusedError: If the server answers no bench here.
        """

    @abstractmethod
    def change_bench_mode(self, mode: BenchMode, quantum_us: int = 0) -> BenchState:
        """Run the bench exact, or loose with `quantum_us` (0 for 1 ms), from the next barrier on.

        Raises:
            SimulationRefusedError: If the quantum is out of range; the
                message is the server's sentence.
        """

    @abstractmethod
    def change_bench(self, join: str, *, delay_us: int = 0, remove: bool = False) -> BenchState:
        """Give the wire `join` a new delay, or remove the join or wire `join`.

        A delay takes effect at the next barrier without a restart; removing
        restarts the bench at 0 s, and the last join or wire gone ends it.

        Raises:
            SimulationRefusedError: If the bench cannot take the change; the
                message is the server's sentence.
        """
