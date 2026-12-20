"""The scenarios part of the scripted inspector (stage E): runs that end on cue."""

from __future__ import annotations

from dataclasses import replace

from looper.application.ports import SimulationRefusedError
from looper.domain.model.scenario_runs import (
    MeasuredValue,
    ReportDocument,
    ReportFormat,
    RunVerdict,
    ScenarioEntry,
    ScenarioOutcome,
    ScenarioRun,
    SweepCoordinate,
    SweepPoint,
)

#: The thermocouple's scenario, as the server lists it.
TC_ENTRY = ScenarioEntry(
    "scenarios/tc-compensation.toml", "tc-compensation", "Error over T_board", runnable=True
)

#: How a run of it ends: one expectation met, one missed.
FINISHED = ScenarioRun(
    run_id=1,
    name="tc-compensation",
    state_text="failed · 1 of 2 expectations met",
    done=True,
    verdict=RunVerdict.FAILED,
    points=(
        SweepPoint(
            0,
            (SweepCoordinate("T_board", 25.0, "25"),),
            (MeasuredValue("error", 0.49, "0.49 °C"),),
        ),
    ),
    outcomes=(
        ScenarioOutcome("None at 25 °C", True, "0.49 °C", 160),
        ScenarioOutcome("Chopping", False, "0.31 °C at T_board 25", 174),
    ),
    report_files=("build/reports/tc-compensation-1.html",),
)


class ScriptedScenarios:
    """Runs that pass through `polls_until_done` states before they end as `finished`."""

    def __init__(self) -> None:
        self.entries: tuple[ScenarioEntry, ...] = (TC_ENTRY,)
        self.finished = FINISHED
        self.polls_until_done = 2
        self.scenario_refusal = ""
        self.started: list[tuple[str, str, bool]] = []
        self.stopped: list[int] = []
        self.report_requests: list[tuple[int, ReportFormat]] = []
        self._polls = 0

    def list_scenarios(self) -> tuple[tuple[ScenarioEntry, ...], str]:
        return self.entries, "" if self.entries else "Put a scenario into scenarios/*.toml."

    def run_scenario(
        self, file: str = "", toml_text: str = "", *, write_report: bool = True
    ) -> int:
        if self.scenario_refusal:
            raise SimulationRefusedError(self.scenario_refusal)
        self.started.append((file, toml_text, write_report))
        return self.finished.run_id

    def stop_scenario_run(self, run_id: int) -> ScenarioRun:
        self.stopped.append(run_id)
        return replace(self.finished, state_text="stopping after point 1", done=False)

    def observe_scenario_runs(self) -> tuple[ScenarioRun, ...]:
        self._polls += 1
        if self._polls <= self.polls_until_done:
            running = ScenarioRun(self.finished.run_id, self.finished.name, f"point {self._polls}")
            return (running,)
        return (self.finished,)

    def read_report(self, run_id: int, format: ReportFormat) -> ReportDocument:  # noqa: A002
        self.report_requests.append((run_id, format))
        return ReportDocument(
            format, f"<{format.value}>".encode(), "text/plain", f"r.{format.value}"
        )

    def describe_scenario_text(self, toml_text: str, *, as_pytest: bool) -> str:
        if as_pytest:
            return "import looper\n\nresult = looper.scenario.run(toml_text=SCENARIO)\n"
        return toml_text
