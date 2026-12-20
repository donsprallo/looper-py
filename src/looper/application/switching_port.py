"""What the port answers about switch networks (circuit simulation, stage D).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. What a network did over time comes in the event stream
(`EventPage.switching_marks`); these are its description, its state now,
whether two nets are connected now, and the faults a test injects.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.switching import SwitchingFault, SwitchingPath, SwitchingState


class SwitchingInspector(ABC):
    """``DescribeSwitching``, ``ObserveSwitching``, ``QuerySwitchingPath`` and a fault."""

    @abstractmethod
    def describe_switching(self) -> SwitchingState:
        """The networks of looper.toml: elements, contacts, chains, the schematic's findings.

        Raises:
            SimulationRefusedError: If the server does not know switch networks.
        """

    @abstractmethod
    def observe_switching(self) -> SwitchingState:
        """The networks with their state now: contacts, groups, findings, budget.

        Raises:
            SimulationRefusedError: If there is no simulation with switch networks here.
        """

    @abstractmethod
    def query_switching_path(self, network: str, from_net: str, to_net: str) -> SwitchingPath:
        """Whether two nets of a network are connected now, and through what.

        Raises:
            SimulationRefusedError: If there is no such network; the server's sentence.
        """

    @abstractmethod
    def set_switching_fault(self, fault: SwitchingFault) -> None:
        """Set or clear a fault, now or at a simulated time; it lasts for the session.

        Raises:
            SimulationRefusedError: If the network has no such element or
                stage; the message is the server's sentence.
        """
