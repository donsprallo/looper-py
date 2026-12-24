"""The contract's tasks and task switches as values of the domain."""

from __future__ import annotations

import pytest

from looper import Task, Tasks, TaskSwitch
from looper.infrastructure import task_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def test_a_task_keeps_its_texts_and_its_entry() -> None:
    view = contract.TaskView(
        context_id=2,
        name="producer",
        state=contract.TASK_STATE_BLOCKED,
        state_text="blocked",
        priority=1,
        priority_text="priority 1",
        stack_words=128,
        stack_text="128 words",
        entry=contract.CodePlace(path="src/app.c", line=40, what="producer_task"),
        switched_in=41,
        run_text="ran 41 times",
        host_stack_bytes=262144,
        host_deepest_bytes=3136,
        host_stack_text="host stack 3 136 B deepest of 262 144 B",
    )

    assert task_translation.tasks_of(contract.TaskList(tasks=[view])) == Tasks(
        (
            Task(
                context_id=2,
                name="producer",
                state="blocked",
                priority=1,
                priority_text="priority 1",
                entry="producer_task",
                path="src/app.c",
                line=40,
                stack_words=128,
                stack_text="128 words",
                switched_in=41,
                run_text="ran 41 times",
                host_deepest_bytes=3136,
                host_stack_bytes=262144,
                host_stack_text="host stack 3 136 B deepest of 262 144 B",
            ),
        )
    )


@pytest.mark.parametrize(
    ("number", "reason"),
    [
        (contract.SWITCH_REASON_YIELD, "yield"),
        (contract.SWITCH_REASON_RACE, "race"),
        (contract.SWITCH_REASON_START, "start"),
        (contract.SWITCH_REASON_UNSPECIFIED, ""),
    ],
)
def test_a_switch_names_both_tasks_and_its_reason(number: int, reason: str) -> None:
    switch = contract.TaskSwitch(
        from_context=1, from_name="idle", to_context=2, to_name="producer", reason=number
    )
    batch = contract.EventBatch(events=[contract.Event(event_seq=4, sim_us=9, task=switch)])

    assert task_translation.switches_of(batch) == (
        TaskSwitch(9, "idle", "producer", reason, 1, 2, 4),
    )
