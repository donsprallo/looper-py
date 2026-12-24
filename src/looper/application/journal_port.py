"""What the port answers about one kind of event in the recording.

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.journal import JournalPage, JournalSelection


class JournalInspector(ABC):
    """``ReadEvents``, narrowed to one kind of event."""

    @abstractmethod
    def read_journal(
        self, epoch: int, selection: JournalSelection, from_event_seq: int | None = None
    ) -> JournalPage:
        """One page of the selected events.

        The first page (`from_event_seq` None) begins at the selection's
        time; the next ones where the page before said.
        """
