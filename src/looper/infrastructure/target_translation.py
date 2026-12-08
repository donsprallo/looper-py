"""A board's target view, turned into the values of the domain (looper-srv#17)."""

from __future__ import annotations

from looper.domain.model.target import BoardFault, FaultBit, Target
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
        fault=fault_of(message),
    )


def fault_of(message: contract.TargetView) -> BoardFault | None:
    """The fault the core stands in, ``FAULT_KIND_MEM_MANAGE`` as ``mem_manage``; or None."""
    if not message.HasField("fault") or message.fault.kind == contract.FAULT_KIND_NONE:
        return None
    fault = message.fault
    return BoardFault(
        kind=contract.FaultKind.Name(fault.kind).removeprefix("FAULT_KIND_").lower(),
        title=fault.title_text,
        short=fault.short_text,
        bits=tuple(FaultBit(one.register, one.name, one.text) for one in fault.bits),
        stacked_place=place_of(fault.stacked_at),
        stacked_pc_text=fault.stacked_pc_text,
        stacked_lr_text=fault.stacked_lr_text,
        fault_address=fault.fault_address,
        fault_address_text=fault.fault_address_text,
        advice=fault.advice_text,
        imprecise=fault.imprecise,
    )


def place_of(message: contract.CodePlace) -> tuple[str, int] | None:
    """A line of the firmware as ``(path, line)``, or None where the server names none."""
    if not message.line:
        return None
    return (message.path, message.line)
