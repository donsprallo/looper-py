"""Running a scenario through looper-srv and waiting for its verdict (circuit simulation, stage E).

``simulation.scenario.run("scenarios/x.toml")`` asks the server to run the
file headless, in an instance of the build of its own, follows the run
until it ends, and collects the report in every layout. The server judges;
this only waits, tells a caller how far the run has come, and gives up --
stopping the run -- when it takes longer than the test allows.
"""

from __future__ import annotations

import time
from collections.abc import Callable

from looper.application.scenario_port import ScenarioInspector
from looper.domain.model.scenario_result import ScenarioResult
from looper.domain.model.scenario_runs import (
    ReportDocument,
    ReportFormat,
    ScenarioEntry,
    ScenarioRun,
)

#: How long a run may take before it is stopped, unless the test says otherwise.
DEFAULT_TIMEOUT_SECONDS = 600.0
#: How often the runs are asked for while one runs.
POLL_SECONDS = 0.2

#: What is told how far a run has come, each time its state changes.
Progress = Callable[[ScenarioRun], None]


class ScenarioTimeoutError(TimeoutError):
    """A run took longer than the test allowed; it was asked to stop."""


class Scenarios:
    """The scenarios of the project a server serves, and running them."""

    def __init__(self, inspector: ScenarioInspector) -> None:
        self._inspector = inspector

    def list(self) -> tuple[ScenarioEntry, ...]:
        """Every file in the project's ``scenarios/``, with what keeps each from running."""
        entries, _ = self._inspector.list_scenarios()
        return entries

    def run(
        self,
        file: str = "",
        *,
        toml_text: str = "",
        write_report: bool = True,
        timeout_s: float = DEFAULT_TIMEOUT_SECONDS,
        on_progress: Progress | None = None,
    ) -> ScenarioResult:
        """Run a scenario and wait for its verdict.

        Args:
            file: The scenario file below the project, ``scenarios/x.toml``.
            toml_text: The scenario itself, for one that has no file.
            write_report: Have the server write the report into
                ``build/reports/`` too; the result carries it either way.
            timeout_s: How long the run may take before it is stopped.
            on_progress: Told the run each time its state changes.

        Raises:
            ValueError: If neither or both of `file` and `toml_text` are given.
            SimulationRefusedError: If the scenario cannot run; the message is
                its first finding with its line.
            ScenarioTimeoutError: If the run took longer than `timeout_s`.
        """
        if bool(file) == bool(toml_text):
            raise ValueError("name a scenario file or give its toml_text, not both")
        run_id = self._inspector.run_scenario(file, toml_text, write_report=write_report)
        finished = self._finished(run_id, timeout_s, on_progress or _told_nobody)
        return ScenarioResult(finished, self._reports(run_id))

    def text(self, toml_text: str, *, as_pytest: bool = False) -> str:
        """The scenario as the server writes it into a file, or as a pytest that runs it."""
        return self._inspector.describe_scenario_text(toml_text, as_pytest=as_pytest)

    def _finished(self, run_id: int, timeout_s: float, on_progress: Progress) -> ScenarioRun:
        """The run once it ended; stopped and raised when the time is up."""
        deadline = time.monotonic() + timeout_s
        told = ""
        while True:
            run = self._run(run_id)
            if run.state_text != told or run.done:
                on_progress(run)
                told = run.state_text
            if run.done:
                return run
            if time.monotonic() > deadline:
                stopped = self._inspector.stop_scenario_run(run_id)
                raise ScenarioTimeoutError(
                    f"{stopped.name} did not end within {timeout_s} s: {stopped.state_text}"
                )
            time.sleep(POLL_SECONDS)

    def _run(self, run_id: int) -> ScenarioRun:
        """The run as the server sees it now."""
        runs = self._inspector.observe_scenario_runs()
        found = next((run for run in runs if run.run_id == run_id), None)
        return found if found is not None else ScenarioRun(run_id)

    def _reports(self, run_id: int) -> tuple[ReportDocument, ...]:
        """The finished run's report in every layout."""
        return tuple(self._inspector.read_report(run_id, layout) for layout in ReportFormat)


def _told_nobody(run: ScenarioRun) -> None:
    """The progress of a run nobody asked to follow."""
