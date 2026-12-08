"""What the port answers about a board at a debug probe (board debugging, looper-srv#17).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. A server that runs a simulation refuses these with its
sentence, a server at a board without a licence with the Pro sentence.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.target import Target


class BoardDebugInspector(ABC):
    """The core of the chip at the probe."""

    @abstractmethod
    def read_target(self) -> Target:
        """The chip and what its core does now.

        Raises:
            SimulationRefusedError: If the server runs a simulation and no
                board; the message is its sentence.
            ProFeatureLockedError: If the licence does not unlock hardware.
        """
