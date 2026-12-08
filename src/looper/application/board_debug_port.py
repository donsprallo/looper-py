"""What the port answers about a board at a debug probe (board debugging, looper-srv#17).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. A server that runs a simulation refuses these with its
sentence, a server at a board without a licence with the Pro sentence.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from looper.domain.model.registers import RegisterMap, RegisterValue
from looper.domain.model.rtt import RttBlock
from looper.domain.model.target import Target


class BoardDebugInspector(ABC):
    """The core of the chip at the probe, its peripheral registers, and RTT."""

    @abstractmethod
    def read_target(self) -> Target:
        """The chip and what its core does now.

        Raises:
            SimulationRefusedError: If the server runs a simulation and no
                board; the message is its sentence.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """

    @abstractmethod
    def describe_registers(self) -> RegisterMap:
        """The chip's peripherals, registers and fields from its SVD file.

        A map without peripherals says why in `unavailable_text`.

        Raises:
            SimulationRefusedError: If the server runs a simulation.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """

    @abstractmethod
    def read_registers(
        self,
        register_ids: Sequence[int],
        with_side_effects: bool,  # noqa: FBT001 - the contract's flag
    ) -> tuple[RegisterValue, ...]:
        """Read registers of the map from the chip, never writing one.

        Raises:
            SimulationRefusedError: If there is no map, or the server runs a
                simulation; the message says why.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """

    @abstractmethod
    def read_rtt(self) -> RttBlock:
        """The firmware's RTT control block and its channels, or why there is none.

        Raises:
            SimulationRefusedError: If the server runs a simulation.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """

    @abstractmethod
    def write_rtt(self, channel: int, data: bytes) -> None:
        """Write bytes into a down channel, for the firmware to read.

        Raises:
            SimulationRefusedError: If the channel is not a down channel, or
                the server runs a simulation; the message is its sentence.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """
