"""What the port answers about a watch's number format and the firmware's size on the target.

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. Both are the contract wave 2026-12, lane A: looper-srv#10
(``FormatWatch``) and looper-srv#12 (``ObserveFootprint``).
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.footprint import Footprint
from looper.domain.model.variables import Watch, WatchFormat


class TargetViewInspector(ABC):
    """A watch written in another number format, and the cross ELF's footprint."""

    @abstractmethod
    def format_watch(self, channel_id: int, format: WatchFormat) -> Watch:  # noqa: A002 - the contract's word
        """Write a watch's value in another format; its samples stay numbers.

        Raises:
            SimulationRefusedError: If there is no such watch, or its type
                cannot be shown so (a float in hex, 16 bits as a char); the
                message says what to choose instead.
        """

    @abstractmethod
    def read_footprint(self) -> Footprint:
        """The firmware's size on the target; one that is not `available` says why."""
