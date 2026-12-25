"""Whether a run used a module: waited for, and failed with the server's sentences."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import ModuleState, ModuleUsage, RunUsage, Simulation
from looper.application import code_reading

UNUSED = RunUsage(
    is_counting=True,
    is_complete=True,
    summary_text="1 of 1 module never ran a public function",
    modules=(ModuleUsage("lib/nvm", state=ModuleState.NEVER_RAN, state_text="0 of 3 ran"),),
)
USED = RunUsage(used=True, is_counting=True, is_complete=True)


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(code_reading, "POLL_SECONDS", 0.0)


def test_a_used_module_passes_once_every_file_is_read() -> None:
    inspector = ScriptedInspector()
    inspector.module_usage = [RunUsage(is_counting=True), RunUsage(is_counting=True), USED]

    assert Simulation(inspector).expect_used("nvm") is USED
    assert inspector.usage_asks == ["nvm"] * 3


def test_an_unused_module_fails_with_the_server_s_summary() -> None:
    inspector = ScriptedInspector()
    inspector.module_usage = [UNUSED]

    with pytest.raises(AssertionError) as failed:
        Simulation(inspector).expect_used("nvm")

    assert str(failed.value) == (
        "expected nvm to be used: 1 of 1 module never ran a public function\n  lib/nvm: 0 of 3 ran"
    )


def test_a_build_that_does_not_count_fails_at_once_with_the_note() -> None:
    inspector = ScriptedInspector()
    inspector.module_usage = [RunUsage(note="start the counting build")]

    with pytest.raises(AssertionError, match="expected nvm to be used: start the counting build"):
        Simulation(inspector).expect_used("nvm")
    assert inspector.usage_asks == ["nvm"]


def test_an_empty_name_is_an_error_and_not_every_module() -> None:
    with pytest.raises(ValueError, match="needs a module's name"):
        Simulation(ScriptedInspector()).expect_used("")
