"""Looking things up in the Architect's readings."""

from __future__ import annotations

import pytest

from looper import (
    CodeContext,
    CodeContexts,
    CodeFunction,
    CodeFunctions,
    CodeMeasure,
    MachineState,
    MachineTransition,
    SharedVariable,
    StackBound,
    StackBounds,
    StateMachine,
)


def test_a_context_and_a_shared_variable_are_found_by_name() -> None:
    main, log = CodeContext("main"), SharedVariable("log_head")
    contexts = CodeContexts((main,), (log,))

    assert contexts.context("main") is main
    assert contexts.shared_variable("log_head") is log
    with pytest.raises(KeyError, match="the contexts: main"):
        contexts.context("isr/TIM2")
    with pytest.raises(KeyError, match="the shared ones: log_head"):
        contexts.shared_variable("count")


def test_a_missing_bound_names_the_contexts() -> None:
    with pytest.raises(KeyError, match="the contexts: main"):
        StackBounds((StackBound("main"),)).of("task/a")


def test_a_function_and_its_measure_are_found_by_name() -> None:
    nesting = CodeMeasure("nesting", 2.0)
    functions = CodeFunctions((CodeFunction("step", measures=(nesting,)),))

    assert functions.names == ("step",)
    assert functions.function("step").measure("nesting") is nesting
    with pytest.raises(KeyError, match="among the 1 of the project"):
        functions.function("stop")
    with pytest.raises(KeyError, match="the measures: nesting"):
        functions.function("step").measure("goto")


def test_a_machine_that_is_not_followed_reached_nothing() -> None:
    slow = MachineState("slow", is_initial=True, is_reached=True)
    fast = MachineState("fast", is_reached=True, is_current=True)
    edge = MachineTransition("slow", "fast")

    still = StateMachine("1", "mode", (slow,), (edge,))
    followed = StateMachine("1", "mode", (slow, fast), (edge,), is_followed=True)

    assert (still.initial, still.current, still.reached) == ("slow", "", ())
    assert (followed.current, followed.reached) == ("fast", ("slow", "fast"))
    assert still.leads("slow", "fast")
    assert not still.leads("fast", "slow")
