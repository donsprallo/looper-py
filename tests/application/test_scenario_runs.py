"""Running a scenario through the port: started, followed, judged by the server (stage E)."""

from __future__ import annotations

from dataclasses import replace

import pytest

from doubles import ScriptedInspector
from looper import (
    ReportFormat,
    RunVerdict,
    ScenarioRun,
    ScenarioTimeoutError,
    Simulation,
    SimulationRefusedError,
)
from looper.application import scenarios


def _simulation() -> tuple[Simulation, ScriptedInspector]:
    inspector = ScriptedInspector()
    return Simulation(inspector), inspector


@pytest.fixture(autouse=True)
def _no_waiting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(scenarios, "POLL_SECONDS", 0.0)


def test_a_file_is_run_by_its_path_and_its_verdict_is_the_server_s() -> None:
    simulation, inspector = _simulation()

    result = simulation.scenario.run("scenarios/tc-compensation.toml")

    assert inspector.started == [("scenarios/tc-compensation.toml", "", True)]
    assert result.verdict is RunVerdict.FAILED and not result.passed
    assert [outcome.met for outcome in result.outcomes] == [True, False]
    assert result.points[0].measure("error").value == 0.49
    assert result.points[0].coordinate("T_board") == 25.0
    assert result.report_files == ("build/reports/tc-compensation-1.html",)


def test_the_report_comes_in_every_layout() -> None:
    simulation, inspector = _simulation()

    result = simulation.scenario.run(toml_text="[scenario]\nname = 'x'\n", write_report=False)

    assert inspector.started == [("", "[scenario]\nname = 'x'\n", False)]
    assert [layout for _, layout in inspector.report_requests] == list(ReportFormat)
    assert result.report(ReportFormat.JUNIT).content == b"<junit>"


def test_the_failures_text_names_each_missed_expectation_with_its_line() -> None:
    simulation, _ = _simulation()

    result = simulation.scenario.run("scenarios/tc-compensation.toml")

    assert result.failures_text.splitlines() == [
        "tc-compensation: failed -- failed · 1 of 2 expectations met",
        "  line 174: Chopping (0.31 °C at T_board 25)",
    ]


def test_a_passed_run_has_no_failures_text() -> None:
    simulation, inspector = _simulation()
    inspector.finished = replace(inspector.finished, verdict=RunVerdict.PASSED, outcomes=())

    result = simulation.scenario.run("scenarios/tc-compensation.toml")

    assert result.passed and result.failures_text == ""


def test_progress_is_told_each_state_once_and_the_end() -> None:
    simulation, _ = _simulation()
    told: list[ScenarioRun] = []

    simulation.scenario.run("scenarios/tc-compensation.toml", on_progress=told.append)

    assert [run.state_text for run in told] == [
        "point 1",
        "point 2",
        "failed · 1 of 2 expectations met",
    ]


def test_a_scenario_with_a_mistake_is_refused_with_its_line() -> None:
    simulation, inspector = _simulation()
    inspector.scenario_refusal = "line 3: duration needs a unit"

    with pytest.raises(SimulationRefusedError, match="line 3"):
        simulation.scenario.run(toml_text="[scenario]\n")


def test_a_run_that_takes_too_long_is_stopped() -> None:
    simulation, inspector = _simulation()
    inspector.polls_until_done = 1_000_000

    with pytest.raises(ScenarioTimeoutError, match="stopping after point 1"):
        simulation.scenario.run("scenarios/tc-compensation.toml", timeout_s=0.0)

    assert inspector.stopped == [1]


def test_a_file_and_a_text_are_not_both_taken() -> None:
    simulation, _ = _simulation()

    with pytest.raises(ValueError, match="not both"):
        simulation.scenario.run("scenarios/x.toml", toml_text="[scenario]")
    with pytest.raises(ValueError, match="not both"):
        simulation.scenario.run()


def test_the_project_s_scenarios_are_listed() -> None:
    simulation, _ = _simulation()

    assert [entry.file for entry in simulation.scenario.list()] == [
        "scenarios/tc-compensation.toml"
    ]


def test_a_scenario_reads_as_the_pytest_the_server_writes() -> None:
    simulation, _ = _simulation()

    assert "looper.scenario.run(toml_text=SCENARIO)" in simulation.scenario.text(
        "[scenario]", as_pytest=True
    )
