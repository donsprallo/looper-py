"""What several PWM legs did together: their joint states over a window (free).

A commutation changes several phases at one nanosecond, but the stream
carries one event per phase. Joined by ``since_ns``, the changes made at one
moment are one joint state, whatever their order in the stream, and what
stood between two of them for no time at all is none. A change of the duty
alone leaves the joint state as it is.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from itertools import groupby

from looper.domain.model.pwm import PwmChange, PwmOutput, PwmWindow
from looper.domain.model.pwm_legs import PwmLeg

NANOSECONDS_PER_MICROSECOND = 1_000


@dataclass(frozen=True)
class JointState:
    """What every phase's switches did from one moment on.

    Attributes:
        since_ns: From when, to the nanosecond.
        legs: Each phase's state, in the order the phases were named; None
            while a phase's state is not known. A stopped output is ``OFF``:
            neither of its switches conducts.
    """

    since_ns: int
    legs: tuple[PwmLeg | None, ...]

    @property
    def floats(self) -> bool:
        """Whether no switch of any phase conducts: the motor is not driven."""
        return all(leg is PwmLeg.OFF for leg in self.legs)


def joint_states(windows: Sequence[PwmWindow]) -> tuple[JointState, ...]:
    """The joint states the phases took, oldest first, each different from the one before.

    The first is how the window began. Where that is not known, they start
    when every phase has reported once.
    """
    legs = [_conducting(window.start) if window.start_is_known else None for window in windows]
    states = [JointState(windows[0].start_us * NANOSECONDS_PER_MICROSECOND, tuple(legs))]
    for since_ns, together in groupby(_by_time(windows), key=lambda one: one[0]):
        for _, phase, leg in together:
            legs[phase] = leg
        if tuple(legs) != states[-1].legs:
            states.append(JointState(since_ns, tuple(legs)))
    known = next((at for at, state in enumerate(states) if None not in state.legs), len(states))
    return tuple(states[known:])


def _by_time(windows: Sequence[PwmWindow]) -> list[tuple[int, int, PwmLeg | None]]:
    """Every phase's changes by when they hold; one phase's of one moment stay in their order."""
    changes = [
        (change.since_ns, phase, _conducting(change))
        for phase, window in enumerate(windows)
        for change in window.changes
    ]
    return sorted(changes, key=lambda one: one[0])


def _conducting(state: PwmOutput | PwmChange) -> PwmLeg | None:
    """What the switches do: nothing while the output is stopped."""
    return state.leg if state.enabled else PwmLeg.OFF
