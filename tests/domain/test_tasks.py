"""Looking a task up by its name."""

from __future__ import annotations

import pytest

from looper import Task, Tasks


def test_a_task_is_found_by_its_name() -> None:
    consumer = Task(2, "consumer")

    assert Tasks((Task(1, "producer"), consumer)).task("consumer") is consumer


def test_a_missing_task_names_what_there_is() -> None:
    with pytest.raises(KeyError, match="the tasks: producer"):
        Tasks((Task(1, "producer"),)).task("consumer")


def test_without_an_rtos_the_server_s_word_says_why() -> None:
    with pytest.raises(KeyError, match="No RTOS tasks"):
        Tasks(state_text="No RTOS tasks").task("consumer")
