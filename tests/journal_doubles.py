"""The journal part of the scripted inspector: recorded events, handed out in pages."""

from __future__ import annotations

from looper.domain.model.call_sites import PinChange
from looper.domain.model.event_loss import EventLoss
from looper.domain.model.journal import FirmwareCall, JournalPage, JournalSelection
from looper.domain.model.readings import Exchange
from looper.domain.model.tasks import Tasks, TaskSwitch

#: How many event numbers one page covers, so that paging is exercised.
PAGE_NUMBERS = 2


class ScriptedJournal:
    """Cuts pages out of a fixed recording, as the server does: by time first, then by number."""

    def __init__(self) -> None:
        self.recorded: tuple[PinChange | FirmwareCall | TaskSwitch | Exchange, ...] = ()
        self.tasks = Tasks()
        self.journal_asks: list[JournalSelection] = []
        self.journal_lost = EventLoss()
        self.journal_cleared = False
        self.journal_reads_behind = 0
        self.journal_now_us = 0

    def read_tasks(self) -> Tasks:
        return self.tasks

    def read_journal(
        self, epoch: int, selection: JournalSelection, from_event_seq: int | None = None
    ) -> JournalPage:
        first_page = from_event_seq is None
        if first_page:
            self.journal_asks.append(selection)
        numbers = [one.event_seq for one in self.recorded if one.sim_us >= selection.since_us]
        end = max((one.event_seq + 1 for one in self.recorded), default=0)
        start = min(numbers, default=end) if from_event_seq is None else from_event_seq
        if self.journal_reads_behind > 0:
            self.journal_reads_behind -= 1
            return JournalPage(next_event_seq=start)
        stop = min(start + PAGE_NUMBERS, end)
        inside = [one for one in self.recorded if start <= one.event_seq < stop]
        kept = [one for one in inside if one.sim_us <= selection.until_us]
        return JournalPage(
            pin_changes=tuple(
                one
                for one in kept
                if isinstance(one, PinChange)
                and selection.kind == "pins"
                and one.pin_id in selection.pin_ids
            ),
            calls=tuple(
                one
                for one in kept
                if isinstance(one, FirmwareCall)
                and selection.kind == "calls"
                and (not selection.functions or one.function in selection.functions)
            ),
            task_switches=tuple(
                one
                for one in kept
                if isinstance(one, TaskSwitch) and selection.kind == "task switches"
            ),
            frames=tuple(
                one
                for one in kept
                if isinstance(one, Exchange)
                and selection.kind == "frames"
                and one.bus_id in selection.bus_ids
                and (not selection.bus_addresses or one.address in selection.bus_addresses)
            ),
            next_event_seq=max(start, stop),
            sim_now_us=self.journal_now_us,
            lost=self.journal_lost if first_page else EventLoss(),
            epoch_changed=self.journal_cleared,
        )
