"""What the port answers about the lines of the firmware's code that caused events (free).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. The server reads the lines from the build it runs.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable

from looper.domain.model.call_sites import CallSite


class CallSiteInspector(ABC):
    """The call sites the event stream carries, named by file, line and function."""

    @abstractmethod
    def resolve_call_sites(self, call_sites: Iterable[int]) -> tuple[CallSite, ...]:
        """The line of each link-time address; one the build cannot name is left out.

        Raises:
            SimulationRefusedError: If there is no simulation, or the server
                does not name call sites.
        """
