"""`looper.scenario.run`: which project it starts and how it names the file to the server."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest

import looper
from doubles import ScriptedInspector
from looper import Simulation
from looper.application import scenarios


class StartedProjects:
    """Stands in for `looper.run`: writes down what it starts, serves a scripted simulation."""

    def __init__(self) -> None:
        self.inspector = ScriptedInspector()
        self.started: list[tuple[Path, dict[str, Any]]] = []

    @contextmanager
    def run(self, definition: Path, **options: Any) -> Iterator[Simulation]:
        self.started.append((definition, options))
        yield Simulation(self.inspector)


@pytest.fixture
def projects(monkeypatch: pytest.MonkeyPatch) -> StartedProjects:
    started = StartedProjects()
    monkeypatch.setattr(looper.scenario, "run_simulation", started.run)
    monkeypatch.setattr(scenarios, "POLL_SECONDS", 0.0)
    return started


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """A project with a looper.toml and a scenario below it."""
    (tmp_path / "scenarios").mkdir()
    (tmp_path / "looper.toml").write_text("", encoding="utf-8")
    (tmp_path / "scenarios" / "tc.toml").write_text("", encoding="utf-8")
    return tmp_path


def test_the_looper_toml_above_the_file_is_started_held(
    projects: StartedProjects, project: Path
) -> None:
    result = looper.scenario.run(project / "scenarios" / "tc.toml", server="srv", build=False)

    definition, options = projects.started[0]
    assert definition == project / "looper.toml"
    assert options == {"virtual": True, "build": False, "server": "srv"}
    assert projects.inspector.started == [("scenarios/tc.toml", "", True)]
    assert result.name == "tc-compensation"


def test_a_file_is_named_from_the_project_s_folder(
    projects: StartedProjects, project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(project / "scenarios")

    looper.scenario.run("tc.toml")

    assert projects.inspector.started[0][0] == "scenarios/tc.toml"


def test_a_text_runs_in_the_working_directory_s_project(projects: StartedProjects) -> None:
    looper.scenario.run(toml_text="[scenario]", write_report=False)

    assert projects.started[0][0] == Path("looper.toml")
    assert projects.inspector.started == [("", "[scenario]", False)]


def test_a_named_definition_wins(projects: StartedProjects, project: Path) -> None:
    other = project / "other.toml"

    looper.scenario.run(project / "scenarios" / "tc.toml", definition=other)

    assert projects.started[0][0] == other


def test_a_file_outside_any_project_says_so(projects: StartedProjects, tmp_path: Path) -> None:
    lonely = tmp_path / "lonely.toml"
    lonely.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match=r"no looper\.toml lies above"):
        looper.scenario.run(lonely)


def test_neither_or_both_is_a_mistake(projects: StartedProjects) -> None:
    with pytest.raises(ValueError, match="not both"):
        looper.scenario.run()
    with pytest.raises(ValueError, match="not both"):
        looper.scenario.run("x.toml", toml_text="[scenario]")
    assert projects.started == []
