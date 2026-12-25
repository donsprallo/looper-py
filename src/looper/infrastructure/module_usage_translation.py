"""Which modules a run used, from the contract into the domain."""

from __future__ import annotations

from looper.domain.model.module_usage import FunctionUsage, ModuleState, ModuleUsage, RunUsage
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: What the counts say about a module, by the contract's number.
STATES = {
    contract.MODULE_USAGE_STATE_NOT_COUNTED: ModuleState.NOT_COUNTED,
    contract.MODULE_USAGE_STATE_NEVER_RAN: ModuleState.NEVER_RAN,
    contract.MODULE_USAGE_STATE_USED: ModuleState.USED,
    contract.MODULE_USAGE_STATE_NOTHING_PUBLIC: ModuleState.NOTHING_PUBLIC,
}


def usage_of(message: contract.ModuleUsageView) -> RunUsage:
    """The modules asked for, with what ran of them."""
    return RunUsage(
        used=message.used,
        is_counting=message.counting,
        modules=tuple(_module_of(one) for one in message.modules),
        summary_text=message.summary_text,
        since_us=message.since_us,
        at_us=message.at_us,
        is_complete=message.progress.complete,
        note=message.note,
    )


def _module_of(message: contract.ModuleUsageViewEntry) -> ModuleUsage:
    return ModuleUsage(
        name=message.name,
        layer=message.layer,
        state=STATES.get(message.state, ModuleState.NOT_COUNTED),
        state_text=message.state_text,
        public_functions=message.public_functions,
        functions_run=message.functions_run,
        calls=message.calls,
        functions=tuple(_function_of(one) for one in message.functions),
    )


def _function_of(message: contract.FunctionUsageView) -> FunctionUsage:
    return FunctionUsage(
        name=message.name,
        path=message.path,
        line=message.line,
        is_counted=message.counted,
        calls=message.calls,
        calls_text=message.calls_text,
    )
