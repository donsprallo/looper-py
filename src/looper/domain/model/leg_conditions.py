"""A condition on the states of PWM legs, a trigger's (free).

The simulation looks at the legs where a change of them takes effect. What it
refuses -- an output that is no leg, a leg asked for twice, a looper-rt that
does not look at legs -- comes as the server's sentence.
"""

from __future__ import annotations

from dataclasses import dataclass

from looper.domain.model.pwm_legs import PwmLeg


@dataclass(frozen=True)
class LegLevel:
    """A PWM leg stands in a state, or in any other one.

    Attributes:
        name: The output, by its name in contract.toml: ``[pwm.W]`` is ``W``.
        state: The state.
        negated: Any state but this one. A stopped output stands in no state,
            so it matches neither.
    """

    name: str
    state: PwmLeg
    negated: bool = False


@dataclass(frozen=True)
class LegPattern:
    """Every PWM leg named stands in its state at one moment; fires on becoming true.

    One leg, or a step of a commutation. Legs that change at the same instant
    are one change: what holds only between two of them never fires. For a
    trigger alone or as a part of a `SequenceCondition`; a chain of the signal
    graph refuses it.
    """

    legs: tuple[LegLevel, ...]
