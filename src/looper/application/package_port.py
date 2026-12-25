"""What the port answers about the project's packages (free).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.packages import Packages


class PackageInspector(ABC):
    """The packages the project imports."""

    @abstractmethod
    def read_packages(self) -> Packages:
        """Every package, and whether the next build finds them."""
