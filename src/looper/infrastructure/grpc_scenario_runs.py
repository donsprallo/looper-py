"""A project's scenarios over gRPC, mixed into `GrpcInspector` (circuit simulation, stage E).

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusals into the port's.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.scenario_port import ScenarioInspector
from looper.domain.model.scenario_runs import (
    ReportDocument,
    ReportFormat,
    ScenarioEntry,
    ScenarioRun,
)
from looper.infrastructure import scenario_run_translation as translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

EMPTY = contract.Empty()


class GrpcScenarioRunCalls(ScenarioInspector):
    """``ListScenarios``, ``RunScenario`` and the rest of the group, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def list_scenarios(self) -> tuple[tuple[ScenarioEntry, ...], str]:
        """Every scenario file of the project, and the sentence when there is none."""
        listed = self._call(self._stub.ListScenarios, EMPTY)
        return tuple(translation.entry_of(one) for one in listed.scenarios), listed.empty_text

    def run_scenario(
        self, file: str = "", toml_text: str = "", *, write_report: bool = True
    ) -> int:
        """Start a run; a scenario that cannot run is refused with its first finding."""
        request = translation.run_request_of(file, toml_text, write_report)
        started = self._call(self._stub.RunScenario, request)
        self._taken(started.ack)
        return int(started.run_id)

    def stop_scenario_run(self, run_id: int) -> ScenarioRun:
        """Ask a run to stop; the run as it stands."""
        request = contract.ScenarioRunChoice(run_id=run_id)
        return translation.run_of(self._call(self._stub.StopScenarioRun, request))

    def observe_scenario_runs(self) -> tuple[ScenarioRun, ...]:
        """Every run the server knows, oldest first."""
        runs = self._call(self._stub.ObserveScenarioRuns, EMPTY).runs
        return tuple(translation.run_of(one) for one in runs)

    def read_report(self, run_id: int, format: ReportFormat) -> ReportDocument:  # noqa: A002
        """A finished run's report in one layout."""
        request = contract.ReportRequest(run_id=run_id, format=translation.REPORT_FORMATS[format])
        return translation.report_of(format, self._call(self._stub.GetReport, request))

    def describe_scenario_text(self, toml_text: str, *, as_pytest: bool) -> str:
        """The scenario as a file, or as a pytest that runs it, in the server's words."""
        kind = contract.SCENARIO_TEXT_PYTEST if as_pytest else contract.SCENARIO_TEXT_FILE
        request = contract.ScenarioTextRequest(toml_text=toml_text, kind=kind)
        return str(self._call(self._stub.DescribeScenarioText, request).text)
