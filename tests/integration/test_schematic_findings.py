"""The board's schematic checked against its files: `looper-srv inspect` (KiCad bridge, K5, K6).

looper-docs' ``fixtures/blinky/looper-schematic-faults.toml`` names blinky's
KiCad netlist and has three faults built in (S1, S3, S5). With Pro unlocked
as in a checkout (``LOOPER_DEV_EDITION=pro``, a debug build) the findings are
exactly those; the board names its parts from the schematic either way. Needs
a looper-docs checkout beside this one and a looper-srv that checks
schematics; skips without them.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

import pytest

import looper
from looper.infrastructure.looper_cli import LISTEN_ANYWHERE_LOCAL, LooperCliRun, RunCommand
from server_under_test import FIXTURES, SRV_EXE, server_command

DEFINITION = FIXTURES / "blinky" / "looper-schematic-faults.toml"


@dataclass(frozen=True)
class InspectCommand(RunCommand):
    """``looper-srv inspect``: the project's code, without a simulation."""

    def arguments(self) -> list[str]:
        """The whole command line."""
        return [
            *self.program,
            "inspect",
            str(self.definition),
            "--listen",
            LISTEN_ANYWHERE_LOCAL,
            "--stop-on-stdin-close",
        ]


@pytest.fixture(scope="module")
def inspected() -> Iterator[looper.Simulation]:
    """The faulty variant's code, served without a simulation, Pro unlocked."""
    if not DEFINITION.is_file() or not SRV_EXE.is_file():
        pytest.skip(f"no fixture at {DEFINITION} or no looper-srv at {SRV_EXE}")
    with pytest.MonkeyPatch.context() as environment:
        environment.setenv("LOOPER_DEV_EDITION", "pro")
        process = LooperCliRun.start(
            InspectCommand(program=server_command(), definition=DEFINITION)
        )
    simulation = looper.connect(process.address)
    try:
        if "schematic" not in simulation.description.capabilities:
            pytest.skip("the server reads no schematic")
        yield simulation
    finally:
        simulation.close()
        process.stop()


def test_three_built_in_faults_give_three_findings(inspected: looper.Simulation) -> None:
    findings = inspected.schematic_findings()

    assert [finding.check for finding in findings.findings] == ["S1", "S3", "S5"]
    line = findings.findings[1]
    assert (line.node_key, line.part_ref, line.pin_name) == ("device:converter", "U3", "PA3")
    assert line.definition_place is not None and line.definition_place.line == 23


def test_the_board_names_its_parts_from_the_schematic(inspected: looper.Simulation) -> None:
    board = inspected.board()

    converter = board.node("device:converter")
    assert converter is not None and converter.part_text == "U3 · AS8510"
    assert board.schematic_text == "blinky.kicad_sch · rev B"
