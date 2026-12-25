"""The contexts, the stack bounds and the functions, from the contract into the domain."""

from __future__ import annotations

from collections.abc import Iterable

from looper.domain.model.code_contexts import (
    CodeContext,
    CodeContexts,
    SharedAccess,
    SharedVariable,
)
from looper.domain.model.code_functions import CodeFunction, CodeFunctions, CodeMeasure
from looper.domain.model.stack_bounds import StackBound, StackBounds, StackFrame
from looper.infrastructure.analysis_translation import SEVERITIES
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: The kind of a context, by the contract's number.
CONTEXT_KINDS = {
    contract.CONTEXT_KIND_MAIN: "main",
    contract.CONTEXT_KIND_ISR: "isr",
    contract.CONTEXT_KIND_STARTUP: "startup",
    contract.CONTEXT_KIND_TASK: "task",
}


def contexts_of(message: contract.IsrContextView) -> CodeContexts:
    """Every context, and what they share."""
    return CodeContexts(
        contexts=tuple(_context_of(one) for one in message.contexts),
        shared=tuple(_shared_of(one) for one in message.shared),
        is_complete=message.progress.complete,
        note=message.state_text,
    )


def stack_bounds_of(message: contract.StackWorstCaseView) -> StackBounds:
    """Every context's bound, and what they need together."""
    return StackBounds(
        bounds=tuple(_bound_of(one) for one in message.entries),
        total_bytes=message.total_bytes,
        total_text=message.total_text,
        size_bytes=message.size_bytes,
        size_text=message.size_text,
        frames_text=message.frames_text,
        host_hint=message.host_hint,
        is_complete=message.progress.complete,
        note=message.state_text,
    )


def functions_of(message: contract.FunctionMetricsView) -> CodeFunctions:
    """Every function with its measures."""
    return CodeFunctions(
        functions=tuple(_function_of(one) for one in message.functions),
        is_complete=message.progress.complete,
        note=message.note,
    )


def _context_of(message: contract.ExecutionContext) -> CodeContext:
    return CodeContext(
        context_id=message.context_id,
        kind=CONTEXT_KINDS.get(message.kind, ""),
        title=message.title,
        root_function=message.root_function,
        path=message.path,
        line=message.line,
        origin_text=message.origin_text,
        priority_text=message.priority_text,
        stack_text=message.stack_text,
        reach_text=message.reach_text,
        note=message.note,
    )


def _shared_of(message: contract.SharedVariable) -> SharedVariable:
    return SharedVariable(
        variable=message.variable,
        module=message.module,
        type_text=message.type_text,
        is_volatile=message.is_volatile,
        is_atomic=message.is_atomic,
        context_ids=tuple(message.context_ids),
        accesses=tuple(_access_of(one) for one in message.accesses),
        finding_keys=tuple(message.finding_keys),
        severity=SEVERITIES.get(message.worst_tier, ""),
    )


def _access_of(message: contract.SharedAccess) -> SharedAccess:
    return SharedAccess(
        context_id=message.context_id,
        function=message.function,
        kind_text=message.kind_text,
        path=message.place.path,
        line=message.place.line,
        is_locked=message.locked,
        lock_text=message.lock_text,
    )


def _bound_of(message: contract.StackEntry) -> StackBound:
    return StackBound(
        context_id=message.context_id,
        kind=CONTEXT_KINDS.get(message.kind, ""),
        title=message.title,
        is_bounded=message.bounded,
        unbounded_text=message.unbounded_text,
        worst_bytes=message.worst_bytes,
        worst_text=message.worst_text,
        worst_path=_frames_of(message.worst_path),
        measured_bytes=message.measured_bytes,
        measured_text=message.measured_text,
        measured_path=_frames_of(message.measured_path),
        gap_text=message.gap_text,
        limit_bytes=message.limit_bytes,
        limit_text=message.limit_text,
    )


def _frames_of(messages: Iterable[contract.StackPathFrame]) -> tuple[StackFrame, ...]:
    return tuple(
        StackFrame(
            function=one.function,
            module=one.module,
            path=one.path,
            line=one.line,
            frame_bytes=one.bytes,
            note=one.note,
        )
        for one in messages
    )


def _function_of(message: contract.FunctionMeasures) -> CodeFunction:
    return CodeFunction(
        name=message.name,
        signature=message.signature,
        path=message.path,
        first_line=message.first_line,
        last_line=message.last_line,
        module=message.module,
        is_static=message.is_static,
        severity=SEVERITIES.get(message.worst_tier, ""),
        measures=tuple(_measure_of(one) for one in message.measures),
    )


def _measure_of(message: contract.MeasureValue) -> CodeMeasure:
    return CodeMeasure(
        key=message.key,
        value=message.value,
        value_text=message.value_text,
        severity=SEVERITIES.get(message.tier, ""),
        limit_text=message.limit_text,
        explanation=message.explanation,
    )
