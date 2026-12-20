"""Running a project's scenario through looper-srv, without a simulation of the test's own.

``looper.scenario.run("scenarios/x.toml")`` is what *Copy as test code*
writes. It starts ``looper-srv run`` for the project on a held virtual
clock, has the server run the scenario headless in an instance of the build
of its own, waits for the verdict and stops the server again::

    import looper

    def test_tc_compensation() -> None:
        result = looper.scenario.run("scenarios/tc-compensation.toml")
        assert result.passed, result.failures_text

A test that already drives a simulation runs one beside it with
``simulation.scenario.run(...)``. Part of the composition root: it names
`looper.run`, which names the adapters.
"""

from __future__ import annotations

import os
from collections.abc import Sequence
from pathlib import Path

from looper.application.scenarios import DEFAULT_TIMEOUT_SECONDS, Progress, ScenarioTimeoutError
from looper.domain.model.scenario_result import ScenarioResult
from looper.starting import run as run_simulation

#: The build definition a project keeps beside its ``scenarios/``.
DEFINITION_NAME = "looper.toml"

__all__ = ["ScenarioTimeoutError", "run"]


def run(
    file: str | os.PathLike[str] | None = None,
    *,
    toml_text: str | None = None,
    definition: str | os.PathLike[str] | None = None,
    server: str | Sequence[str] | None = None,
    build: bool = True,
    write_report: bool = True,
    timeout_s: float = DEFAULT_TIMEOUT_SECONDS,
    on_progress: Progress | None = None,
) -> ScenarioResult:
    """Run a scenario headless through looper-srv and return its verdict.

    Args:
        file: The scenario file, ``scenarios/x.toml``, as a path from the
            working directory.
        toml_text: The scenario itself, for one without a file.
        definition: The project's build definition; by default the
            ``looper.toml`` nearest above `file`, or in the working directory
            for `toml_text`.
        server: The command that runs the server, as for `looper.run`.
        build: Build the project first, or run what was built last.
        write_report: Have the server write the report into
            ``build/reports/`` too; the result carries it either way.
        timeout_s: How long the run may take before it is stopped.
        on_progress: Told the run each time its state changes.

    Raises:
        ValueError: If neither or both of `file` and `toml_text` are given,
            or no ``looper.toml`` lies above `file`.
        ServerStartError: If the server could not build or start the project.
        SimulationRefusedError: If the scenario cannot run; the message is its
            first finding with its line.
        ScenarioTimeoutError: If the run took longer than `timeout_s`.
    """
    if (file is None) == (toml_text is None):
        raise ValueError("name a scenario file or give its toml_text, not both")
    project = _definition_for(file, definition)
    with run_simulation(project, virtual=True, build=build, server=server) as simulation:
        return simulation.scenario.run(
            _below_project(file, project),
            toml_text=toml_text or "",
            write_report=write_report,
            timeout_s=timeout_s,
            on_progress=on_progress,
        )


def _definition_for(
    file: str | os.PathLike[str] | None, definition: str | os.PathLike[str] | None
) -> Path:
    """The definition named, the one nearest above the scenario file, or the working directory's."""
    if definition is not None:
        return Path(definition)
    if file is None:
        return Path(DEFINITION_NAME)
    for folder in Path(file).resolve().parents:
        if (folder / DEFINITION_NAME).is_file():
            return folder / DEFINITION_NAME
    raise ValueError(f"no {DEFINITION_NAME} lies above {file}; name it with definition=")


def _below_project(file: str | os.PathLike[str] | None, definition: Path) -> str:
    """The scenario file as the server reads it: from the project's folder, with forward slashes."""
    if file is None:
        return ""
    project_folder = definition.resolve().parent
    return Path(os.path.relpath(Path(file).resolve(), project_folder)).as_posix()
