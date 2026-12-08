"""A watch's number format and the footprint on the target, through the port (srv#10, #12)."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import Simulation, SimulationRefusedError, Variable
from looper.application.expectations import Expectations
from target_view_doubles import OVER_RAM


def _simulation() -> tuple[Simulation, ScriptedInspector]:
    inspector = ScriptedInspector()
    inspector.variables = (
        Variable(7, "app.count", "count", "unsigned", 2, 0x2000, is_writable=True),
        Variable(8, "app.letter", "letter", "unsigned", 1, 0x2002, is_writable=True),
    )
    return Simulation(inspector), inspector


def test_a_watch_starts_in_the_format_asked_and_a_natural_one_asks_nothing_more() -> None:
    simulation, inspector = _simulation()

    plain = simulation.watch_variable(7)
    hexed = simulation.watch_variable(8, format="hex")

    assert plain.format == "natural"
    assert hexed.format == "hex"
    assert inspector.format_asks == [(hexed.channel_id, "hex")]


def test_a_format_the_type_cannot_take_is_refused_with_the_server_s_sentence() -> None:
    simulation, _ = _simulation()
    watch = simulation.watch_variable(7)

    with pytest.raises(
        SimulationRefusedError, match="'char' needs an 8-bit integer; app.count is 16 bits"
    ):
        simulation.format_watch(watch.channel_id, "char")


def test_the_footprint_says_why_it_is_missing() -> None:
    simulation, _ = _simulation()

    footprint = simulation.footprint()

    assert not footprint.available
    assert footprint.unavailable_text.startswith("No cross ELF")


def test_a_region_is_found_by_name_and_says_whether_it_fits_its_budget() -> None:
    simulation, inspector = _simulation()
    inspector.footprint = OVER_RAM

    footprint = simulation.footprint()

    assert footprint.region("FLASH").is_within_budget
    assert not footprint.region("RAM").is_within_budget
    with pytest.raises(KeyError, match="the regions are FLASH, RAM"):
        footprint.region("CCMRAM")


def test_a_budget_expectation_fails_with_the_region_over_it_and_holds_for_the_one_within() -> None:
    _, inspector = _simulation()
    inspector.footprint = OVER_RAM

    every = Expectations(inspector).footprint().within_budget().evaluate(for_seconds=0.01)
    flash = Expectations(inspector).footprint().within_budget("FLASH").evaluate(for_seconds=0.01)

    assert not every
    assert "RAM over the budget of 80 % by 1.2 kB" in every.failures[0].line
    assert flash


def test_a_budget_expectation_without_a_cross_elf_fails_with_the_server_s_sentence() -> None:
    _, inspector = _simulation()

    report = Expectations(inspector).footprint().within_budget().evaluate(for_seconds=0.01)

    assert "No cross ELF" in report.failures[0].line
