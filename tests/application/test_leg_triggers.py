"""A trigger on the states of PWM legs, stated by the outputs' names (looper-srv#117)."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import SIX_STEP_FORWARD, LegLevel, LegPattern, PwmLeg, Simulation


@pytest.fixture
def simulation() -> Simulation:
    return Simulation(ScriptedInspector())


def test_a_step_of_a_table_names_every_phase(simulation: Simulation) -> None:
    condition = simulation.triggers.legs(dict(zip("UVW", SIX_STEP_FORWARD[0], strict=True)))

    assert condition == LegPattern(
        (LegLevel("U", PwmLeg.CHOP), LegLevel("V", PwmLeg.LOW), LegLevel("W", PwmLeg.OFF))
    )


def test_a_state_may_be_the_contract_s_word(simulation: Simulation) -> None:
    condition = simulation.triggers.legs({"W": "chop_high"})

    assert condition.legs == (LegLevel("W", PwmLeg.CHOP_HIGH),)


def test_a_word_that_is_no_state_is_a_mistake(simulation: Simulation) -> None:
    with pytest.raises(ValueError, match="floating"):
        simulation.triggers.legs({"W": "floating"})


def test_it_is_armed_as_any_other(simulation: Simulation) -> None:
    triggers = simulation.triggers

    assert triggers.arm(triggers.legs({"W": PwmLeg.OFF})).trigger_id == 1
