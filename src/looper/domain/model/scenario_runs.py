"""A scenario as looper-srv runs it headless, and what came of it (circuit simulation, stage E).

A scenario is a file of the project (``scenarios/*.toml``): start
conditions, a duration, a sweep, measures and expectations. The server runs
it in an instance of the build of its own, judges every expectation and
writes the report; nothing here measures or judges. What a test gets back
is the server's verdict, its numbers and its sentences, and the report's
bytes.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class RunVerdict(Enum):
    """How a run ended, or that it has not yet."""

    RUNNING = "running"
    PASSED = "passed"
    FAILED = "failed"
    ERROR = "error"
    STOPPED = "stopped"


class ReportFormat(Enum):
    """The three layouts of a run's report."""

    HTML = "html"
    JSON = "json"
    JUNIT = "junit"


@dataclass(frozen=True)
class SweepCoordinate:
    """Where on one axis of a sweep a point lies.

    Attributes:
        target: The axis, ``tc_front_end.NT1`` or ``T_board``.
        value: Its value at the point.
        value_text: The server's words for it, ``200 mΩ``.
    """

    target: str
    value: float
    value_text: str = ""


@dataclass(frozen=True)
class MeasuredValue:
    """One measure of the scenario at one point.

    Attributes:
        name: The measure's name in the file, ``tc_error``.
        value: What was measured.
        value_text: With its unit, ``0.49 °C``.
    """

    name: str
    value: float
    value_text: str = ""


@dataclass(frozen=True)
class SweepPoint:
    """A point of the run: where it lay and what was measured there.

    A run without a sweep has one point without coordinates.

    Attributes:
        index: Its number in the sweep, from 0.
        at: Its coordinate on every axis.
        measures: Every measure there.
    """

    index: int
    at: tuple[SweepCoordinate, ...] = ()
    measures: tuple[MeasuredValue, ...] = ()

    def measure(self, name: str) -> MeasuredValue:
        """The measure of that name at this point.

        Raises:
            KeyError: If the scenario measures nothing of that name.
        """
        found = next((one for one in self.measures if one.name == name), None)
        if found is None:
            names = [one.name for one in self.measures]
            raise KeyError(f"no measure {name}; the measures are {names}")
        return found

    def coordinate(self, target: str) -> float:
        """The value of the axis `target` at this point.

        Raises:
            KeyError: If the sweep has no such axis.
        """
        found = next((one for one in self.at if one.target == target), None)
        if found is None:
            raise KeyError(f"no axis {target}; the axes are {[one.target for one in self.at]}")
        return found.value


@dataclass(frozen=True)
class ScenarioOutcome:
    """One expectation of the scenario as the server judged it.

    Attributes:
        text: The expectation in words, the file's ``text`` or the server's.
        met: Whether it was met.
        value_text: What was found, ``0.51 °C at comp_mode 0, T_board 25``.
        line: Its line in the scenario file; 0 for one sent as text.
    """

    text: str
    met: bool
    value_text: str = ""
    line: int = 0


@dataclass(frozen=True)
class ScenarioRun:
    """A run the server knows, running or done.

    Attributes:
        run_id: Its number on this server.
        name: The scenario's name.
        state_text: Where it stands, in the server's words: ``point 4 of 15
            · 0.120 s``, or why it ended.
        done: Whether it ended.
        verdict: How it ended; `RunVerdict.RUNNING` while it runs.
        points: Every point measured so far.
        outcomes: Every expectation judged, once done.
        report_files: Where the server wrote the report, when it was asked to.
    """

    run_id: int
    name: str = ""
    state_text: str = ""
    done: bool = False
    verdict: RunVerdict = RunVerdict.RUNNING
    points: tuple[SweepPoint, ...] = ()
    outcomes: tuple[ScenarioOutcome, ...] = ()
    report_files: tuple[str, ...] = ()


@dataclass(frozen=True)
class ReportDocument:
    """A run's report in one layout.

    Attributes:
        format: The layout.
        content: The file's bytes, as the server laid them out.
        media_type: ``text/html``, ``application/json``, ``application/xml``.
        file_name: The name the server gives it, ``tc-compensation-3.html``.
    """

    format: ReportFormat
    content: bytes
    media_type: str = ""
    file_name: str = ""


@dataclass(frozen=True)
class ScenarioFinding:
    """What keeps a scenario file from running, with its line.

    Attributes:
        line: The line of the file; 0 for the file as a whole.
        text: The server's sentence.
    """

    line: int
    text: str


@dataclass(frozen=True)
class ScenarioEntry:
    """A scenario file of the project.

    Attributes:
        file: Its path below the project, ``scenarios/tc-compensation.toml``.
        name: The scenario's name.
        description: Its description.
        findings: What keeps it from running; none when it runs.
        runnable: Whether it can be run.
    """

    file: str
    name: str = ""
    description: str = ""
    findings: tuple[ScenarioFinding, ...] = ()
    runnable: bool = False
