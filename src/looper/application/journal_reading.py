"""What happened in the recording, by kind, as a test asks for it.

A mixin of `Simulation`, so that both files stay readable. The server
empties the simulation's rings into its log a moment after a run returned,
so a reading waits until the log stands where the clock stood when it was
asked. A test then never needs a pause of its own between running and reading.
"""

from __future__ import annotations

import time
import warnings
from collections.abc import Iterator
from dataclasses import replace

from looper.application.arguments import whole_number
from looper.application.event_window import DEADLINE_SECONDS, POLL_SECONDS
from looper.application.ports import Inspector, SimulationRefusedError, SimulationUnreachableError
from looper.domain.model import Pin
from looper.domain.model.call_sites import PinChange
from looper.domain.model.journal import FirmwareCall, JournalPage, JournalSelection
from looper.domain.model.tasks import Tasks, TaskSwitch


class JournalReading:
    """The recorded edges, calls and task switches, and the tasks themselves."""

    _inspector: Inspector

    def pin(self, name: str) -> Pin:
        """The pin the firmware calls `name`; `Simulation` has it."""
        raise NotImplementedError

    def pin_edges(self, name: str, since_us: int = 0) -> tuple[PinChange, ...]:
        """Every recorded change of a pin's level, oldest first.

        ``[edge.sim_us for edge in simulation.pin_edges("LED")]`` is when
        the LED switched. The recording begins with the level the firmware
        set the pin up with, an entry at that moment; a `since_us` after it
        leaves it out.

        Args:
            name: The pin, as the firmware calls it.
            since_us: Only from this simulated microsecond on.

        Raises:
            SimulationRefusedError: If there is no pin of that name, or
                another client cleared the recording meanwhile.
        """
        pin_id = self.pin(name).pin_id
        pages = self._journal("pins", since_us, pin_ids=(pin_id,))
        return tuple(one for page in pages for one in page.pin_changes)

    def calls(self, function: str = "", since_us: int = 0) -> tuple[FirmwareCall, ...]:
        """Every recorded call into the hardware layer, oldest first.

        How often a function was called is `timings`; this is the order and
        the moment of each call: ``[call.function for call in
        simulation.calls()][:2]`` is what the firmware did first. Empty when
        the build does not record calls (``record_calls = true`` in
        looper.toml).

        Args:
            function: Only the calls of this adapter function.
            since_us: Only from this simulated microsecond on.

        Raises:
            SimulationRefusedError: If another client cleared the recording meanwhile.
        """
        functions = (function,) if function else ()
        pages = self._journal("calls", since_us, functions=functions)
        return tuple(one for page in pages for one in page.calls)

    def tasks(self) -> Tasks:
        """The tasks of the firmware's RTOS as they stand.

        ``simulation.tasks().task("consumer").priority``. Without an RTOS
        there are none, and ``state_text`` says why.
        """
        return self._inspector.read_tasks()

    def task_switches(self, since_us: int = 0) -> tuple[TaskSwitch, ...]:
        """Every recorded switch of the scheduler, oldest first; none without an RTOS.

        Args:
            since_us: Only from this simulated microsecond on.

        Raises:
            SimulationRefusedError: If another client cleared the recording meanwhile.
        """
        pages = self._journal("task switches", since_us)
        return tuple(one for page in pages for one in page.task_switches)

    def _journal(
        self,
        kind: str,
        since_us: int,
        pin_ids: tuple[int, ...] = (),
        functions: tuple[str, ...] = (),
    ) -> Iterator[JournalPage]:
        """Page after page of one kind, up to the time the clock stands at now."""
        wanted = JournalSelection(kind, since_us, pin_ids=pin_ids, functions=functions)
        return journal_pages(self._inspector, wanted)


def journal_pages(inspector: Inspector, wanted: JournalSelection) -> Iterator[JournalPage]:
    """Page after page of what is wanted, up to the time the clock stands at now.

    Raises:
        SimulationRefusedError: If another client cleared the recording meanwhile.
        SimulationUnreachableError: If the log never gets that far.
    """
    whole_number("since_us", wanted.since_us)
    run = inspector.run_state()
    return _pages(inspector, run.epoch, replace(wanted, until_us=run.now_us))


def _pages(inspector: Inspector, epoch: int, selection: JournalSelection) -> Iterator[JournalPage]:
    """Every page of a selection, once the log has got as far as it reaches."""
    give_up_at = time.monotonic() + DEADLINE_SECONDS
    reached: int | None = None
    while True:
        page = inspector.read_journal(epoch, selection, reached)
        _refuse_if_cleared(page)
        _warn_if_lost(page, selection.kind)
        yield page
        moved = reached is None or page.next_event_seq > reached
        reached = page.next_event_seq
        if moved:
            continue
        if page.sim_now_us >= selection.until_us:
            return
        _wait_for_the_log(give_up_at)


def _refuse_if_cleared(page: JournalPage) -> None:
    if page.epoch_changed:
        raise SimulationRefusedError(
            "the recording was cleared while it was being read; "
            "read again to start from the new recording"
        )


def _warn_if_lost(page: JournalPage, kind: str) -> None:
    """Say that the list has holes: a test that counts would otherwise count too few."""
    if page.lost.total == 0:
        return
    warnings.warn(
        f"the recorded {kind} may have holes{page.lost.note()}", RuntimeWarning, stacklevel=2
    )


def _wait_for_the_log(give_up_at: float) -> None:
    if time.monotonic() > give_up_at:
        raise SimulationUnreachableError("the server's event log did not catch up with its clock")
    time.sleep(POLL_SECONDS)
