"""What the port answers about the project's code: the Architect's readings (Pro).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. Every reading can be partial while the server still reads the
project's files, and says so.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.code_contexts import CodeContexts
from looper.domain.model.code_functions import CodeFunctions
from looper.domain.model.module_usage import RunUsage
from looper.domain.model.stack_bounds import StackBounds
from looper.domain.model.state_machines import MachineName, StateMachine


class ArchitectInspector(ABC):
    """The contexts, the stack bounds, the functions and the state machines."""

    @abstractmethod
    def read_code_contexts(self) -> CodeContexts:
        """Every context, and every variable they share."""

    @abstractmethod
    def read_stack_bounds(self, context_id: str) -> StackBounds:
        """Every context's bound, with the path of the one named."""

    @abstractmethod
    def read_code_functions(self) -> CodeFunctions:
        """Every function with its measures."""

    @abstractmethod
    def read_module_usage(self, module: str) -> RunUsage:
        """What ran of the modules `module` means, or of every one when it is empty."""

    @abstractmethod
    def read_machine_names(self) -> tuple[MachineName, ...]:
        """Every state machine found so far."""

    @abstractmethod
    def read_machine(self, machine_id: str) -> StateMachine:
        """One of them, with its run when it is followed."""

    @abstractmethod
    def follow_machine(self, machine_id: str, variable_path: str) -> None:
        """Record the run of a machine from now on.

        Raises:
            SimulationRefusedError: If the server refuses the variable.
        """
