"""The tasks of looper's FreeRTOS firmware and the switches between them (looper-py#17).

Two tasks and a queue: the producer sends a number every 5 ticks, the
consumer takes it and drives the LED.

Needs looper-docs, FreeRTOS-Kernel and looper-freertos checked out beside
each other and a C compiler, and skips without them.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator

import pytest

import looper
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "freertos_firmware" / "looper.toml"
BESIDE = FIXTURES.parent.parent
NEEDED = (DEFINITION, BESIDE / "FreeRTOS-Kernel", BESIDE / "looper-freertos")


@pytest.fixture
def simulation(monkeypatch: pytest.MonkeyPatch) -> Iterator[looper.Simulation]:
    """The firmware on a halted clock, the Pro parts unlocked."""
    missing = [str(path) for path in NEEDED if not path.exists()]
    if missing:
        pytest.skip(f"the FreeRTOS firmware needs {', '.join(missing)}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    monkeypatch.setenv("LOOPER_DEV_EDITION", "pro")
    with run_alone(DEFINITION, virtual=True) as started:
        yield started


def test_the_tasks_are_read_by_name(simulation: looper.Simulation) -> None:
    simulation.advance(0.1)

    tasks = simulation.tasks()

    producer, consumer = tasks.task("producer"), tasks.task("consumer")
    assert (producer.entry, consumer.entry) == ("producer", "consumer")
    assert producer.switched_in > 0
    assert 0 < producer.host_deepest_bytes < producer.host_stack_bytes
    assert tasks.state_text == ""


def test_the_switches_begin_with_the_start_and_only_the_race_mode_forces_one(
    simulation: looper.Simulation,
) -> None:
    simulation.advance(0.05)
    raced_from = simulation.run_state().now_us
    quiet = simulation.task_switches()
    with simulation.race("BUTTON"):
        simulation.advance(0.1)

    raced = simulation.task_switches(since_us=raced_from)

    assert quiet[0].reason == "start"
    assert {one.to_name for one in quiet} >= {"producer", "consumer"}
    assert "race" not in {one.reason for one in quiet}
    assert "race" in {one.reason for one in raced}


def test_the_code_s_tasks_share_a_count_and_each_has_a_stack_bound(
    simulation: looper.Simulation,
) -> None:
    contexts = simulation.architect.contexts()
    stack = simulation.architect.stack("task/producer")

    producer = contexts.context("task/producer")
    assert (producer.kind, producer.root_function) == ("task", "producer")
    count = contexts.shared_variable("shared_count")
    assert count.context_ids == ("task/producer", "task/consumer")
    findings = {one.key: one for one in simulation.findings().findings}
    assert [findings[key].severity for key in count.finding_keys] == ["critical"]
    bound = stack.of("task/producer")
    assert bound.is_bounded
    assert bound.worst_path[0].function == "producer"
    assert sum(frame.frame_bytes for frame in bound.worst_path) == bound.worst_bytes
