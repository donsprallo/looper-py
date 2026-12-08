"""A board's target view, turned into the values of the domain (looper-srv#17)."""

from __future__ import annotations

from looper.domain.model.target import Target
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def target_of(message: contract.TargetView) -> Target:
    """The chip and its core, ``CORE_STATE_LOCKED_UP`` as ``locked_up``."""
    return Target(
        chip=message.chip,
        core_state=contract.CoreState.Name(message.core_state).removeprefix("CORE_STATE_").lower(),
        pc_text=message.pc_text,
        halt_reason_text=message.halt_reason_text,
        problem_text=message.problem_text,
        probe_text=message.probe_text,
        halted_at=place_of(message.halted_at),
    )


def place_of(message: contract.CodePlace) -> tuple[str, int] | None:
    """A line of the firmware as ``(path, line)``, or None where the server names none."""
    if not message.line:
        return None
    return (message.path, message.line)
