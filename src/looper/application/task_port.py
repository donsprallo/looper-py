"""What the port answers about the firmware's RTOS tasks (free).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.tasks import Tasks


class TaskInspector(ABC):
    """The tasks of the firmware's RTOS."""

    @abstractmethod
    def read_tasks(self) -> Tasks:
        """Every task with where it stands, or why there is none."""
