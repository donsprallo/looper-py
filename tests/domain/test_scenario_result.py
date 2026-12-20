"""What a finished scenario run tells a test: verdict, failures, points, reports (stage E)."""

from __future__ import annotations

import pytest

from looper import (
    MeasuredValue,
    ReportDocument,
    ReportFormat,
    RunVerdict,
    ScenarioOutcome,
    ScenarioResult,
    ScenarioRun,
    SweepPoint,
)


def test_a_run_that_ended_in_an_error_says_why_in_the_server_s_words() -> None:
    run = ScenarioRun(1, "x", "the firmware's life ended at 0.2 s", True, RunVerdict.ERROR)

    result = ScenarioResult(run)

    assert not result.passed
    assert result.failures_text == "x: error -- the firmware's life ended at 0.2 s"


def test_a_missed_expectation_sent_as_text_has_no_line() -> None:
    missed = ScenarioOutcome("never negative", False)
    run = ScenarioRun(1, "x", "failed", True, RunVerdict.FAILED, outcomes=(missed,))

    assert ScenarioResult(run).failures_text.splitlines()[1] == "  never negative"
    assert ScenarioResult(run).failures == (missed,)


def test_a_report_is_found_by_its_layout_or_the_layout_s_name() -> None:
    junit = ReportDocument(ReportFormat.JUNIT, b"<junit>", "application/xml", "x.xml")
    result = ScenarioResult(ScenarioRun(1), reports=(junit,))

    assert result.report("junit") is junit
    assert result.report(" JUnit ") is junit
    assert result.report(ReportFormat.JUNIT) is junit
    with pytest.raises(ValueError, match="'pdf' is no report layout"):
        result.report("pdf")


def test_a_report_the_server_did_not_give_is_a_key_error() -> None:
    with pytest.raises(KeyError, match="json"):
        ScenarioResult(ScenarioRun(1)).report(ReportFormat.JSON)


def test_a_point_names_its_measures_and_axes_when_one_is_missing() -> None:
    point = SweepPoint(0, measures=(MeasuredValue("error", 0.5),))

    with pytest.raises(KeyError, match=r"\['error'\]"):
        point.measure("drop")
    with pytest.raises(KeyError, match="no axis T_board"):
        point.coordinate("T_board")
