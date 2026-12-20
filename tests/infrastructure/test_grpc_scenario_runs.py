"""A project's scenarios through the gRPC adapter: start, runs, reports, text (stage E).

Not `test_grpc_scenarios`, which is about the scenario blocks of a chain.
"""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import ReportFormat, RunVerdict, SimulationRefusedError
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

#: A finished run of the thermocouple's scenario, as the server sends it.
FINISHED = contract.ScenarioRunView(
    run_id=3,
    name="tc-compensation",
    state_text="passed · 5 of 5 expectations met",
    done=True,
    verdict=contract.RUN_VERDICT_PASSED,
    points=[
        contract.SweepPoint(
            index=2,
            at=[contract.SweepCoordinate(target="T_board", value=25.0, value_text="25")],
            measures=[contract.MeasuredValue(name="error", value=0.49, value_text="0.49 °C")],
        )
    ],
    outcomes=[
        contract.ExpectationOutcome(text="None at 25 °C", met=True, value_text="0.49", line=9)
    ],
    report_files=["build/reports/tc-compensation-3.html"],
)


class ScenarioServicer(service.InspectorServicer):  # type: ignore[misc]
    """A server with one scenario and one finished run, that writes down what it was asked."""

    def __init__(self) -> None:
        self.run_requests: list[Any] = []
        self.report_requests: list[Any] = []
        self.text_requests: list[Any] = []
        self.stops: list[int] = []

    def ListScenarios(self, request: Any, context: Any) -> contract.ScenarioList:
        finding = contract.ScenarioFinding(line=3, text="duration needs a unit")
        entry = contract.ScenarioEntry(file="scenarios/broken.toml", findings=[finding])
        return contract.ScenarioList(scenarios=[entry])

    def RunScenario(self, request: Any, context: Any) -> contract.ScenarioRunStarted:
        self.run_requests.append(request)
        if request.toml_text == "broken":
            refused = contract.Ack(refusal=contract.REFUSAL_INVALID, refusal_text="line 1: what?")
            return contract.ScenarioRunStarted(ack=refused)
        return contract.ScenarioRunStarted(run_id=3, ack=contract.Ack())

    def ObserveScenarioRuns(self, request: Any, context: Any) -> contract.ScenarioRunList:
        return contract.ScenarioRunList(runs=[FINISHED])

    def StopScenarioRun(self, request: Any, context: Any) -> contract.ScenarioRunView:
        self.stops.append(request.run_id)
        if request.run_id != 3:
            context.abort(grpc.StatusCode.NOT_FOUND, f"no run {request.run_id} is known")
        return FINISHED

    def GetReport(self, request: Any, context: Any) -> contract.ReportDocument:
        self.report_requests.append(request)
        return contract.ReportDocument(
            content=b"<testsuites/>", media_type="application/xml", file_name="tc-3.xml"
        )

    def DescribeScenarioText(self, request: Any, context: Any) -> contract.ScenarioText:
        self.text_requests.append(request)
        return contract.ScenarioText(text="looper.scenario.run(toml_text=SCENARIO)")


@pytest.fixture
def servicer() -> ScenarioServicer:
    return ScenarioServicer()


@pytest.fixture
def inspector(servicer: ScenarioServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_file_is_sent_by_its_path_and_a_text_as_text(
    inspector: GrpcInspector, servicer: ScenarioServicer
) -> None:
    assert inspector.run_scenario("scenarios/tc.toml") == 3
    inspector.run_scenario(toml_text="[scenario]", write_report=False)

    by_file, by_text = servicer.run_requests
    assert (by_file.WhichOneof("source"), by_file.file, by_file.write_report) == (
        "file",
        "scenarios/tc.toml",
        True,
    )
    assert (by_text.WhichOneof("source"), by_text.write_report) == ("toml_text", False)


def test_a_refused_start_is_a_refusal_with_the_server_s_sentence(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="line 1: what"):
        inspector.run_scenario(toml_text="broken")


def test_a_run_comes_with_its_verdict_points_and_outcomes(inspector: GrpcInspector) -> None:
    (run,) = inspector.observe_scenario_runs()

    assert (run.run_id, run.done, run.verdict) == (3, True, RunVerdict.PASSED)
    assert run.points[0].measure("error").value_text == "0.49 °C"
    assert run.points[0].at[0].target == "T_board"
    assert (run.outcomes[0].met, run.outcomes[0].line) == (True, 9)
    assert run.report_files == ("build/reports/tc-compensation-3.html",)


def test_a_report_is_asked_for_in_its_layout(
    inspector: GrpcInspector, servicer: ScenarioServicer
) -> None:
    document = inspector.read_report(3, ReportFormat.JUNIT)

    assert servicer.report_requests[0].format == contract.REPORT_FORMAT_JUNIT
    assert (document.format, document.content) == (ReportFormat.JUNIT, b"<testsuites/>")
    assert document.media_type == "application/xml"


def test_stopping_an_unknown_run_is_a_refusal(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="no run 9"):
        inspector.stop_scenario_run(9)


def test_a_listed_file_carries_its_findings(inspector: GrpcInspector) -> None:
    (entries, empty_text) = inspector.list_scenarios()

    assert entries[0].findings[0].line == 3 and not entries[0].runnable
    assert empty_text == ""


def test_the_text_is_asked_for_as_a_pytest(
    inspector: GrpcInspector, servicer: ScenarioServicer
) -> None:
    text = inspector.describe_scenario_text("[scenario]", as_pytest=True)

    assert servicer.text_requests[0].kind == contract.SCENARIO_TEXT_PYTEST
    assert text == "looper.scenario.run(toml_text=SCENARIO)"
