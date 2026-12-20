"""Scenarios run headless by looper-srv, from a test (circuit simulation, stage E).

The thermocouple example of looper-docs keeps ``scenarios/tc-compensation.toml``:
the error of the firmware's temperature over T_board, per compensation mode,
judged by the server. ``looper.scenario.run`` starts the project and has the
server run it beside; blinky runs an ad-hoc scenario beside the test's own
simulation, which stays where it stood.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them. ``LOOPER_FIXTURES`` points at the fixtures elsewhere; the
examples lie beside them. The thermocouple's model, ``ThermocoupleFrontEnd``,
comes from looper-models, whose Python the server finds through
``LOOPER_MODELS_PYTHON``; without it those tests skip.
"""

from __future__ import annotations

import shutil
import xml.etree.ElementTree as ElementTree
from collections.abc import Iterator

import pytest

import looper
from fixture_lock import simulation_of
from server_under_test import FIXTURES, run_alone, server_command

THERMOCOUPLE = FIXTURES.parent / "examples" / "thermocouple"
TC_SCENARIO = THERMOCOUPLE / "scenarios" / "tc-compensation.toml"
BLINKY = FIXTURES / "blinky" / "looper.toml"

#: A scenario of blinky as a window's XY plot sends it: one expectation met, one missed.
BLINKY_TICKS = """
[scenario]
name = "blinky-ticks"
duration = "20 ms"

[[measure]]
name = "last_sample"
watch = "last_sample_us"
statistic = "last"

[[expect]]
text = "a sample was taken"
measure = "last_sample"
between = [0, 1e12]

[[expect]]
text = "never: a negative time"
measure = "last_sample"
between = [-2, -1]
"""

pytestmark = pytest.mark.skipif(
    shutil.which("gcc") is None and shutil.which("clang") is None, reason="no C compiler on PATH"
)


@pytest.fixture(scope="module")
def tc_result() -> looper.ScenarioResult:
    """The thermocouple's scenario, run once for the module."""
    if not TC_SCENARIO.is_file():
        pytest.skip(f"no scenario at {TC_SCENARIO}")
    told: list[looper.ScenarioRun] = []
    with simulation_of(THERMOCOUPLE / "looper.toml"):
        result = looper.scenario.run(TC_SCENARIO, server=server_command(), on_progress=told.append)
    assert told and told[-1].done
    if "looper-models is not installed" in result.run.state_text:
        pytest.skip("the server finds no looper-models; set LOOPER_MODELS_PYTHON")
    return result


@pytest.fixture(scope="module")
def blinky() -> Iterator[looper.Simulation]:
    """blinky, built, started on a halted clock and attached to."""
    if not BLINKY.is_file():
        pytest.skip(f"no fixture at {BLINKY}")
    with run_alone(BLINKY, virtual=True) as started:
        yield started


def test_the_thermocouple_s_compensation_passes(tc_result: looper.ScenarioResult) -> None:
    assert tc_result.passed, tc_result.failures_text
    assert tc_result.name == "tc-compensation"
    assert len(tc_result.outcomes) == 5 and all(outcome.met for outcome in tc_result.outcomes)


def test_every_point_of_the_sweep_is_measured(tc_result: looper.ScenarioResult) -> None:
    assert len(tc_result.points) == 15
    at_25 = [
        point
        for point in tc_result.points
        if point.coordinate("comp_mode") == 0 and point.coordinate("T_board") == 25
    ]
    assert at_25[0].measure("error").value == pytest.approx(0.49, abs=0.05)


def test_the_report_comes_in_three_layouts_and_was_written(
    tc_result: looper.ScenarioResult,
) -> None:
    junit = tc_result.report(looper.ReportFormat.JUNIT)
    suite = ElementTree.fromstring(junit.content).find("testsuite")

    assert suite is not None and suite.get("tests") == "5"
    assert tc_result.report(looper.ReportFormat.HTML).content.lstrip().startswith(b"<!DOCTYPE")
    assert tc_result.report(looper.ReportFormat.JSON).media_type == "application/json"
    assert {name.rsplit(".", 1)[-1] for name in tc_result.report_files} == {"html", "json", "xml"}


def test_an_ad_hoc_scenario_runs_beside_the_test_s_simulation(blinky: looper.Simulation) -> None:
    before = blinky.simulated_seconds

    result = blinky.scenario.run(toml_text=BLINKY_TICKS, write_report=False)

    assert result.verdict is looper.RunVerdict.FAILED
    assert [outcome.met for outcome in result.outcomes] == [True, False]
    assert "never: a negative time" in result.failures_text
    assert result.report_files == ()
    assert blinky.simulated_seconds == before


def test_a_scenario_with_a_mistake_is_refused_with_its_line(blinky: looper.Simulation) -> None:
    broken = '[scenario]\nname = "x"\nduration = "2"\n'

    with pytest.raises(looper.SimulationRefusedError, match="^line 3: "):
        blinky.scenario.run(toml_text=broken)


def test_the_pytest_the_server_writes_calls_this_library(blinky: looper.Simulation) -> None:
    text = blinky.scenario.text(BLINKY_TICKS, as_pytest=True)

    assert "looper.scenario.run(toml_text=SCENARIO)" in text
    assert "def test_blinky_ticks() -> None:" in text
