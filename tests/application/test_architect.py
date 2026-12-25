"""The Architect's readings: waited for, looked up by name, followed in the run."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import (
    CodeFunctions,
    Simulation,
    SimulationRefusedError,
    StackBound,
    StackBounds,
    StateMachine,
)
from looper.application import code_reading


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(code_reading, "POLL_SECONDS", 0.0)


def test_the_stack_is_read_again_until_every_file_is_read() -> None:
    inspector = ScriptedInspector()
    task = StackBound("task/a", worst_bytes=128)
    inspector.stack_bounds = [StackBounds(), StackBounds((task,), is_complete=True)]

    bounds = Simulation(inspector).architect.stack("task/a")

    assert bounds.of("task/a") is task
    assert inspector.stack_asks == ["task/a", "task/a"]


def test_a_partial_reading_comes_back_when_the_time_is_up() -> None:
    inspector = ScriptedInspector()
    inspector.code_functions = CodeFunctions()

    assert not Simulation(inspector).architect.functions(wait_seconds=0.0).is_complete


def test_a_machine_is_found_by_its_variable() -> None:
    inspector = ScriptedInspector()
    inspector.machines = (StateMachine("1", "mode"), StateMachine("2", "phase"))

    assert Simulation(inspector).architect.state_machine("phase").machine_id == "2"


def test_a_missing_machine_lists_what_there_is() -> None:
    inspector = ScriptedInspector()
    inspector.machines = (StateMachine("1", "mode"),)

    with pytest.raises(SimulationRefusedError, match=r"named 'phase'; there is: mode \(1\)$"):
        Simulation(inspector).architect.state_machine("phase")


def test_two_machines_of_one_name_are_told_apart_by_the_window_s() -> None:
    inspector = ScriptedInspector()
    inspector.machines = (StateMachine("a.c", "mode"), StateMachine("b.c", "mode"))
    architect = Simulation(inspector).architect

    with pytest.raises(SimulationRefusedError, match=r"mode \(a.c\), mode \(b.c\)"):
        architect.state_machine("mode")
    assert architect.state_machine("mode (b.c)").machine_id == "b.c"


def test_a_missing_machine_says_when_the_code_was_not_read_in_full() -> None:
    inspector = ScriptedInspector()
    inspector.code_functions = CodeFunctions()

    with pytest.raises(SimulationRefusedError, match="not every file was read yet"):
        Simulation(inspector).architect.state_machine("mode", wait_seconds=0.0)


@pytest.mark.parametrize(
    ("machine", "instance", "followed"),
    [
        (StateMachine("1", "mode"), "", "mode"),
        (StateMachine("1", "C.mode", is_field=True, instances=("one.mode",)), "", "one.mode"),
        (StateMachine("1", "C.mode", is_field=True, instances=("a", "b")), "b", "b"),
    ],
)
def test_a_machine_is_followed_on_its_variable(
    machine: StateMachine, instance: str, followed: str
) -> None:
    inspector = ScriptedInspector()
    inspector.machines = (machine,)

    Simulation(inspector).architect.follow(machine.name, instance)

    assert inspector.followed == [("1", followed)]


def test_a_field_with_several_instances_asks_for_one() -> None:
    inspector = ScriptedInspector()
    inspector.machines = (StateMachine("1", "C.mode", is_field=True, instances=("a", "b")),)

    with pytest.raises(SimulationRefusedError, match="name the instance: a, b"):
        Simulation(inspector).architect.follow("C.mode")
    assert inspector.followed == []
