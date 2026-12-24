"""The firmware's RTOS tasks over gRPC, mixed into `GrpcInspector`."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.task_port import TaskInspector
from looper.domain.model.tasks import Tasks
from looper.infrastructure import task_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcTaskCalls(TaskInspector):
    """``ObserveTasks``, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def read_tasks(self) -> Tasks:
        """Every task, or why there is none."""
        return task_translation.tasks_of(self._call(self._stub.ObserveTasks, contract.Empty()))
