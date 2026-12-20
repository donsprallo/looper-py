"""A project's scenarios, their runs and reports, between the contract and the domain (stage E).

Not `scenario_translation`, which carries the scenario blocks of a chain.
"""

from __future__ import annotations

from looper.domain.model.scenario_runs import (
    MeasuredValue,
    ReportDocument,
    ReportFormat,
    RunVerdict,
    ScenarioEntry,
    ScenarioFinding,
    ScenarioOutcome,
    ScenarioRun,
    SweepCoordinate,
    SweepPoint,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: How a run ended, by the contract's numbers.
VERDICTS = {
    contract.RUN_VERDICT_UNSPECIFIED: RunVerdict.RUNNING,
    contract.RUN_VERDICT_PASSED: RunVerdict.PASSED,
    contract.RUN_VERDICT_FAILED: RunVerdict.FAILED,
    contract.RUN_VERDICT_ERROR: RunVerdict.ERROR,
    contract.RUN_VERDICT_STOPPED: RunVerdict.STOPPED,
}

#: The report's layouts, by the contract's numbers.
REPORT_FORMATS = {
    ReportFormat.HTML: contract.REPORT_FORMAT_HTML,
    ReportFormat.JSON: contract.REPORT_FORMAT_JSON,
    ReportFormat.JUNIT: contract.REPORT_FORMAT_JUNIT,
}


def run_of(message: contract.ScenarioRunView) -> ScenarioRun:
    """A run as the server sees it; a verdict this library does not know reads as an error."""
    return ScenarioRun(
        run_id=message.run_id,
        name=message.name,
        state_text=message.state_text,
        done=message.done,
        verdict=VERDICTS.get(message.verdict, RunVerdict.ERROR),
        points=tuple(_point_of(one) for one in message.points),
        outcomes=tuple(
            ScenarioOutcome(one.text, one.met, one.value_text, one.line) for one in message.outcomes
        ),
        report_files=tuple(message.report_files),
    )


def _point_of(message: contract.SweepPoint) -> SweepPoint:
    return SweepPoint(
        index=message.index,
        at=tuple(SweepCoordinate(one.target, one.value, one.value_text) for one in message.at),
        measures=tuple(
            MeasuredValue(one.name, one.value, one.value_text) for one in message.measures
        ),
    )


def entry_of(message: contract.ScenarioEntry) -> ScenarioEntry:
    """A scenario file of the project, with what keeps it from running."""
    return ScenarioEntry(
        file=message.file,
        name=message.name,
        description=message.description,
        findings=tuple(ScenarioFinding(one.line, one.text) for one in message.findings),
        runnable=message.runnable,
    )


def report_of(layout: ReportFormat, message: contract.ReportDocument) -> ReportDocument:
    """A run's report in the layout it was asked in."""
    return ReportDocument(layout, message.content, message.media_type, message.file_name)


def run_request_of(file: str, toml_text: str, write_report: bool) -> contract.ScenarioRunRequest:  # noqa: FBT001
    """Run the file below the project, or else the scenario's text."""
    if file:
        return contract.ScenarioRunRequest(file=file, write_report=write_report)
    return contract.ScenarioRunRequest(toml_text=toml_text, write_report=write_report)
