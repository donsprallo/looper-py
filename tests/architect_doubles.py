"""The Architect's part of the scripted inspector: fixed readings, partial ones first."""

from __future__ import annotations

from looper.domain.model.code_contexts import CodeContexts
from looper.domain.model.code_functions import CodeFunctions
from looper.domain.model.module_usage import RunUsage
from looper.domain.model.stack_bounds import StackBounds
from looper.domain.model.state_machines import MachineName, StateMachine


class ScriptedArchitect:
    """Hands out the readings a test gave it, and writes down what is followed."""

    def __init__(self) -> None:
        self.code_contexts = CodeContexts(is_complete=True)
        self.stack_bounds = [StackBounds(is_complete=True)]
        self.stack_asks: list[str] = []
        self.code_functions = CodeFunctions(is_complete=True)
        self.module_usage = [RunUsage(is_counting=True, is_complete=True)]
        self.usage_asks: list[str] = []
        self.machines: tuple[StateMachine, ...] = ()
        self.followed: list[tuple[str, str]] = []

    def read_code_contexts(self) -> CodeContexts:
        return self.code_contexts

    def read_stack_bounds(self, context_id: str) -> StackBounds:
        self.stack_asks.append(context_id)
        return self.stack_bounds.pop(0) if len(self.stack_bounds) > 1 else self.stack_bounds[0]

    def read_code_functions(self) -> CodeFunctions:
        return self.code_functions

    def read_module_usage(self, module: str) -> RunUsage:
        self.usage_asks.append(module)
        return self.module_usage.pop(0) if len(self.module_usage) > 1 else self.module_usage[0]

    def read_machine_names(self) -> tuple[MachineName, ...]:
        return tuple(
            MachineName(one.machine_id, one.name, f"{one.name} ({one.machine_id})")
            for one in self.machines
        )

    def read_machine(self, machine_id: str) -> StateMachine:
        return next(one for one in self.machines if one.machine_id == machine_id)

    def follow_machine(self, machine_id: str, variable_path: str) -> None:
        self.followed.append((machine_id, variable_path))
