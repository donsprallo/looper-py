"""The Architect's readings over gRPC, mixed into `GrpcInspector`."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.architect_port import ArchitectInspector
from looper.domain.model.code_contexts import CodeContexts
from looper.domain.model.code_functions import CodeFunctions
from looper.domain.model.module_usage import RunUsage
from looper.domain.model.stack_bounds import StackBounds
from looper.domain.model.state_machines import MachineName, StateMachine
from looper.infrastructure import (
    architect_translation,
    machine_translation,
    module_usage_translation,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcArchitectCalls(ArchitectInspector):
    """The Architect's calls, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def read_code_contexts(self) -> CodeContexts:
        """Every context; asked for the main loop, the server lists every shared variable."""
        view = self._call(self._stub.ObserveIsrContexts, contract.IsrContextRequest())
        return architect_translation.contexts_of(view)

    def read_stack_bounds(self, context_id: str) -> StackBounds:
        """Every context's bound, with the path of the one named."""
        request = contract.StackRequest(context_id=context_id)
        view = self._call(self._stub.ObserveStackWorstCase, request)
        return architect_translation.stack_bounds_of(view)

    def read_code_functions(self) -> CodeFunctions:
        """Every function with its measures."""
        view = self._call(self._stub.ObserveFunctionMetrics, contract.ArchitectureRequest())
        return architect_translation.functions_of(view)

    def read_module_usage(self, module: str) -> RunUsage:
        """What ran of the modules `module` means, or of every one when it is empty."""
        request = contract.ModuleUsageRequest(module=module)
        view = self._call(self._stub.ObserveModuleUsage, request)
        return module_usage_translation.usage_of(view)

    def read_machine_names(self) -> tuple[MachineName, ...]:
        """Every state machine found so far."""
        listed = self._call(self._stub.ObserveStateMachines, contract.ImageScope())
        return machine_translation.names_of(listed)

    def read_machine(self, machine_id: str) -> StateMachine:
        """One of them."""
        choice = contract.StateMachineChoice(machine_id=machine_id)
        return machine_translation.machine_of(self._call(self._stub.ObserveStateMachine, choice))

    def follow_machine(self, machine_id: str, variable_path: str) -> None:
        """Record the run of a machine from now on."""
        request = contract.MachineFollowRequest(
            machine_id=machine_id, variable_path=variable_path, follow=True
        )
        self._taken(self._call(self._stub.FollowStateMachine, request))
