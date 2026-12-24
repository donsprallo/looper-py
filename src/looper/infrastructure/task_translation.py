"""The firmware's RTOS tasks and their switches, from the contract into the domain."""

from __future__ import annotations

from looper.domain.model.tasks import Task, Tasks, TaskSwitch
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: Why the scheduler switched, by the contract's number.
REASONS = {
    contract.SWITCH_REASON_YIELD: "yield",
    contract.SWITCH_REASON_BLOCK: "block",
    contract.SWITCH_REASON_TICK: "tick",
    contract.SWITCH_REASON_ISR: "isr",
    contract.SWITCH_REASON_RACE: "race",
    contract.SWITCH_REASON_START: "start",
}


def tasks_of(message: contract.TaskList) -> Tasks:
    """Every task the server lists."""
    return Tasks(tasks=tuple(_task_of(one) for one in message.tasks), state_text=message.state_text)


def switches_of(batch: contract.EventBatch) -> tuple[TaskSwitch, ...]:
    """The task switches on one page of the stream."""
    return tuple(
        TaskSwitch(
            sim_us=event.sim_us,
            from_name=event.task.from_name,
            to_name=event.task.to_name,
            reason=REASONS.get(event.task.reason, ""),
            from_context=event.task.from_context,
            to_context=event.task.to_context,
            event_seq=event.event_seq,
        )
        for event in batch.events
        if event.HasField("task")
    )


def _task_of(message: contract.TaskView) -> Task:
    return Task(
        context_id=message.context_id,
        name=message.name,
        state=message.state_text,
        priority=message.priority,
        priority_text=message.priority_text,
        entry=message.entry.what,
        path=message.entry.path,
        line=message.entry.line,
        stack_words=message.stack_words,
        stack_text=message.stack_text,
        switched_in=message.switched_in,
        run_text=message.run_text,
        host_deepest_bytes=message.host_deepest_bytes,
        host_stack_bytes=message.host_stack_bytes,
        host_stack_text=message.host_stack_text,
    )
