"""What the port answers about a project's scenarios and their runs (circuit simulation, stage E).

Apart from the rest of the port so that both stay readable; `Inspector`
inherits it. The server reads the file, runs it headless in an instance of
the build of its own, judges it and lays out the report; the simulation a
test drives meanwhile stays where it is.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from looper.domain.model.scenario_runs import (
    ReportDocument,
    ReportFormat,
    ScenarioEntry,
    ScenarioRun,
)


class ScenarioInspector(ABC):
    """``ListScenarios``, ``RunScenario``, ``ObserveScenarioRuns``, ``GetReport`` and the rest."""

    @abstractmethod
    def list_scenarios(self) -> tuple[tuple[ScenarioEntry, ...], str]:
        """Every file in the project's ``scenarios/``, and the sentence when there is none.

        Raises:
            SimulationRefusedError: If the server runs no scenarios here (a board).
        """

    @abstractmethod
    def run_scenario(
        self, file: str = "", toml_text: str = "", *, write_report: bool = True
    ) -> int:
        """Start a run of the file below the project, or of the scenario's text; its number.

        Raises:
            SimulationRefusedError: If the scenario cannot run; the message is
                its first finding with its line.
        """

    @abstractmethod
    def stop_scenario_run(self, run_id: int) -> ScenarioRun:
        """Ask a run to stop after the stretch it is in; the run as it stands.

        Raises:
            SimulationRefusedError: If the server knows no such run.
        """

    @abstractmethod
    def observe_scenario_runs(self) -> tuple[ScenarioRun, ...]:
        """Every run the server knows, oldest first."""

    @abstractmethod
    def read_report(self, run_id: int, format: ReportFormat) -> ReportDocument:  # noqa: A002
        """A finished run's report in one layout.

        Raises:
            SimulationRefusedError: If the run has no report yet.
        """

    @abstractmethod
    def describe_scenario_text(self, toml_text: str, *, as_pytest: bool) -> str:
        """The scenario as the file to keep, or as a pytest that runs it."""
