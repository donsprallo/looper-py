"""Triggers on the states of the half bridge test firmware's legs (looper-srv#117).

U, V and W commutate in six steps every 2 ms, open loop: one electrical turn
is 12 ms. W floats in the first and the fourth step, and at 20 ms the bridge
stops.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them, and with a looper-srv or a looper-rt that looks at no legs.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator

import pytest

import looper
from looper import SIX_STEP_FORWARD, LegLevel, LegPattern, PwmLeg, SequenceCondition, TriggerMode
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "pwm_legs" / "looper.toml"
W_FLOATS = LegPattern((LegLevel("W", PwmLeg.OFF),))


@pytest.fixture
def simulation() -> Iterator[looper.Simulation]:
    """The inverter firmware on a halted clock, 1 ms into its first step."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with run_alone(DEFINITION, virtual=True) as started:
        if "pwm_leg_triggers" not in started.description.capabilities:
            pytest.skip("this looper-srv or its looper-rt has no triggers on PWM legs")
        started.advance(0.001)
        yield started


def _counted(simulation: looper.Simulation, condition: looper.TriggerCondition) -> looper.Trigger:
    return simulation.triggers.arm(condition, mode=TriggerMode.NORMAL)


def test_the_run_halts_where_w_is_left_floating(simulation: looper.Simulation) -> None:
    trigger = simulation.triggers.arm(simulation.triggers.legs({"W": PwmLeg.OFF}), post_us=1_000)

    simulation.advance(0.02)
    fired = simulation.triggers.current(trigger)

    assert (fired.state, fired.fires) == (looper.TriggerState.HELD, 1)
    # It floated when the trigger was armed; the fourth step is the first to enter it.
    assert 6_000 < fired.last_fired_at_us < 8_000
    assert round(simulation.simulated_seconds * 1_000_000) == fired.last_fired_at_us + 1_000
    assert simulation.pwm("W").leg is PwmLeg.OFF
    assert fired.description == "W floating"


def test_a_step_of_the_table_fires_once_a_turn(simulation: looper.Simulation) -> None:
    step = simulation.triggers.legs(dict(zip("UVW", SIX_STEP_FORWARD[0], strict=True)))
    trigger = _counted(simulation, step)
    never = _counted(simulation, simulation.triggers.legs({"V": PwmLeg.OFF, "W": PwmLeg.OFF}))

    simulation.advance(0.018)

    fired = simulation.triggers.current(trigger)
    assert fired.fires == 1
    assert 12_000 < fired.last_fired_at_us < 14_000
    assert not simulation.triggers.current(never).has_fired, "only between two changes at once"


def test_a_leg_leaves_a_state_and_a_sequence_follows_it(simulation: looper.Simulation) -> None:
    leaves = _counted(simulation, LegPattern((LegLevel("W", PwmLeg.OFF, negated=True),)))
    low = LegPattern((LegLevel("W", PwmLeg.LOW),))
    missing = _counted(simulation, SequenceCondition(W_FLOATS, low, 1_000, second_absent=True))

    simulation.advance(0.0095)

    left, late = (simulation.triggers.current(one) for one in (leaves, missing))
    assert left.fires == 2
    assert left.description == "W not floating"
    assert late.fires == 1
    assert late.description == "W floating, then no W low on within 1000 µs"


@pytest.mark.parametrize(
    ("legs", "sentence"),
    [
        ((LegLevel("FAN", PwmLeg.OFF),), "FAN is no PWM leg: it is on or off and has a duty."),
        ((LegLevel("X", PwmLeg.OFF),), "there is no PWM output X"),
        (
            (LegLevel("U", PwmLeg.OFF), LegLevel("U", PwmLeg.LOW)),
            "U is asked for twice; a leg has one state at a time.",
        ),
        ((), "a condition on PWM legs names at least one"),
    ],
)
def test_what_no_leg_can_be_asked_for_is_refused(
    simulation: looper.Simulation, legs: tuple[LegLevel, ...], sentence: str
) -> None:
    with pytest.raises(looper.SimulationRefusedError) as refused:
        simulation.triggers.arm(LegPattern(legs))

    assert str(refused.value) == sentence


def test_a_chain_refuses_it_with_the_server_s_sentence(simulation: looper.Simulation) -> None:
    graph = looper.SignalGraph().group("g", "G").when("floats", W_FLOATS, group="g")

    simulation.apply_signal_graph(graph)

    (block,) = simulation.chains()
    assert not block.installed
    assert block.problem == "a PWM condition is a Logic trigger's for now, not a chain's"
