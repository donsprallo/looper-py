"""The firmware's RTOS tasks and the switches between them, as the server reports them (free).

Times are simulated microseconds; every text is the server's.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    """One task of the firmware's RTOS and what it did in this boot.

    Attributes:
        context_id: Its number, as a `TaskSwitch` names it.
        name: The name the firmware gave it.
        state: ``running``, ``ready``, ``blocked`` ... in the server's words.
        priority: Its RTOS priority.
        entry: The function it runs, ``StartProducerTask``; empty when the
            debug information does not name it.
        path: The file `entry` lies in.
        line: The line in it.
        stack_words: The stack the firmware gave it, in the RTOS's words; 0
            when unknown.
        stack_text: The same, ``128 words``.
        switched_in: How often the scheduler switched to it.
        run_text: The same, ``ran 41 times``.
        host_deepest_bytes: The most its host stack held: bytes of this
            computer's build, not of the target.
        host_stack_bytes: The host stack it has.
        host_stack_text: Both, ``host stack 3 136 B deepest of 262 144 B``.
    """

    context_id: int
    name: str
    state: str = ""
    priority: int = 0
    priority_text: str = ""
    entry: str = ""
    path: str = ""
    line: int = 0
    stack_words: int = 0
    stack_text: str = ""
    switched_in: int = 0
    run_text: str = ""
    host_deepest_bytes: int = 0
    host_stack_bytes: int = 0
    host_stack_text: str = ""


@dataclass(frozen=True)
class Tasks:
    """Every task in the RTOS's order.

    Attributes:
        tasks: The tasks; empty when the firmware runs no RTOS.
        state_text: Why there is none, in the server's words; empty otherwise.
    """

    tasks: tuple[Task, ...] = ()
    state_text: str = ""

    def task(self, name: str) -> Task:
        """The task of that name.

        Raises:
            KeyError: If there is none; the message names what there is.
        """
        for one in self.tasks:
            if one.name == name:
                return one
        known = ", ".join(one.name for one in self.tasks) or self.state_text or "none"
        raise KeyError(f"no task {name!r}; the tasks: {known}")


@dataclass(frozen=True)
class TaskSwitch:
    """One switch of the scheduler from a task to another.

    Attributes:
        sim_us: When, in simulated microseconds.
        from_name: The task that ran.
        to_name: The task that runs from now on.
        reason: ``yield`` (the task gave way and stays ready), ``block`` (it
            waits), ``tick`` (the tick made another task due), ``isr`` (an ISR
            did), ``race`` (the race mode forced it) or ``start`` (the
            scheduler started); empty for one this version does not know.
        from_context: The number of the task that ran, a `Task.context_id`.
        to_context: The number of the task that runs from now on.
        event_seq: Its place in the event stream.
    """

    sim_us: int
    from_name: str
    to_name: str
    reason: str
    from_context: int = 0
    to_context: int = 0
    event_seq: int = 0
