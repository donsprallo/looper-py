"""What a test gets back from a finished scenario run (circuit simulation, stage E).

``result = looper.scenario.run("scenarios/x.toml")`` then
``assert result.passed, result.failures_text``. The verdict and every
sentence are the server's; the result only gathers them and keeps the
report's bytes, which stay readable after the server has gone.
"""

from __future__ import annotations

from dataclasses import dataclass

from looper.domain.model.scenario_runs import (
    ReportDocument,
    ReportFormat,
    RunVerdict,
    ScenarioOutcome,
    ScenarioRun,
    SweepPoint,
)


@dataclass(frozen=True)
class ScenarioResult:
    """A finished run with its report in every layout.

    Attributes:
        run: The run as the server saw it end.
        reports: The report as HTML, JSON and JUnit XML.
    """

    run: ScenarioRun
    reports: tuple[ReportDocument, ...] = ()

    @property
    def passed(self) -> bool:
        """Whether the run ended and every expectation was met."""
        return self.run.verdict is RunVerdict.PASSED

    @property
    def verdict(self) -> RunVerdict:
        """How the run ended."""
        return self.run.verdict

    @property
    def name(self) -> str:
        """The scenario's name."""
        return self.run.name

    @property
    def outcomes(self) -> tuple[ScenarioOutcome, ...]:
        """Every expectation as the server judged it."""
        return self.run.outcomes

    @property
    def failures(self) -> tuple[ScenarioOutcome, ...]:
        """The expectations that were not met."""
        return tuple(outcome for outcome in self.run.outcomes if not outcome.met)

    @property
    def points(self) -> tuple[SweepPoint, ...]:
        """Every point of the run, with what was measured there."""
        return self.run.points

    @property
    def report_files(self) -> tuple[str, ...]:
        """Where the server wrote the report; none when it was not asked to."""
        return self.run.report_files

    @property
    def failures_text(self) -> str:
        """Why the run did not pass, one line per missed expectation, for an assert's message.

        A run that ended in an error or was stopped says so in the server's
        words first; empty for a run that passed.
        """
        if self.passed:
            return ""
        lines = [f"{self.run.name}: {self.run.verdict.value} -- {self.run.state_text}"]
        lines.extend(_failure_line(outcome) for outcome in self.failures)
        return "\n".join(lines)

    def report(self, format: ReportFormat | str = ReportFormat.HTML) -> ReportDocument:  # noqa: A002
        """The report in one layout: ``result.report("junit").content``.

        The layout is a `ReportFormat` or its name, ``"html"``, ``"json"`` or
        ``"junit"`` in any case. The document's ``content`` is the text.

        Raises:
            ValueError: If `format` names no layout.
            KeyError: If the server gave no report in that layout.
        """
        layout = _layout(format)
        found = next((one for one in self.reports if one.format is layout), None)
        if found is None:
            raise KeyError(f"the run has no {layout.value} report")
        return found


def _layout(format: ReportFormat | str) -> ReportFormat:  # noqa: A002 - the parameter's name
    """The layout a `ReportFormat` or its name stands for."""
    if isinstance(format, ReportFormat):
        return format
    try:
        return ReportFormat(format.strip().lower())
    except ValueError:
        names = ", ".join(one.value for one in ReportFormat)
        raise ValueError(f"{format!r} is no report layout: use one of {names}") from None


def _failure_line(outcome: ScenarioOutcome) -> str:
    """One missed expectation: its line, its words and what was found."""
    where = f"line {outcome.line}: " if outcome.line else ""
    found = f" ({outcome.value_text})" if outcome.value_text else ""
    return f"  {where}{outcome.text}{found}"
