"""What the Architect reads from looper's C++ blinky, and its machine in a run (looper-py#17).

The controller's mode is a field of a class, held by one object; BUTTON_MODE
switches it from slow to fast.

Needs a looper-docs checkout beside this one and a C++ compiler, and skips
without them. The Architect is Pro: the development switch unlocks it in a
debug build of looper-srv.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator

import pytest

import looper
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "blinky_cpp" / "looper.toml"
MODE = "blinky::BlinkController.state_"


@pytest.fixture
def simulation(monkeypatch: pytest.MonkeyPatch) -> Iterator[looper.Simulation]:
    """blinky_cpp on a halted clock, with the Architect."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("g++") is None and shutil.which("clang++") is None:
        pytest.skip("no C++ compiler on PATH")
    monkeypatch.setenv("LOOPER_DEV_EDITION", "pro")
    with run_alone(DEFINITION, virtual=True) as started:
        yield started


def test_the_code_has_the_functions_and_the_machine(simulation: looper.Simulation) -> None:
    functions = simulation.architect.functions()
    machine = simulation.architect.state_machine(MODE)

    assert functions.is_complete
    assert functions.function("blinky::BlinkController::step").measure("nesting").value < 5
    assert [one.name for one in machine.states] == ["slow", "fast", "alarm", "cooldown"]
    assert (machine.initial, machine.reached) == ("slow", ())
    assert machine.leads("alarm", "cooldown")
    assert not machine.leads("alarm", "fast")


def test_a_followed_machine_tells_where_the_run_was(simulation: looper.Simulation) -> None:
    simulation.architect.follow(MODE)
    button = simulation.pin("BUTTON_MODE").pin_id
    simulation.advance(0.1)
    simulation.toggle_pin(button)
    simulation.advance(0.1)

    machine = simulation.architect.state_machine(MODE)

    assert (machine.is_followed, machine.instance) == (True, "blinky::controller.state_")
    assert machine.reached == ("slow", "fast")
    assert machine.current == "fast"
    assert {(one.source, one.target): one.count for one in machine.transitions if one.count} == {
        ("slow", "fast"): 1
    }
