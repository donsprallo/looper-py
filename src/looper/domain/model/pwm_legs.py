"""The states of a PWM leg -- a half bridge -- and the tables a motor is commutated by (free).

A leg is a PWM output with ``complementary = true`` in contract.toml: a high
and a low switch with a dead time between them. A state names what the
switches do, never a pin's level.

A commutation table is a tuple of joint states, one state per phase in the
order the phases are named, each followed by the next and the last by the
first. The two here are six-step commutation with the Hall sensors, for
firmware that chops both switches of the driven phase; firmware that
switches otherwise has a table of its own, written the same way.
"""

from __future__ import annotations

from enum import StrEnum


class PwmLeg(StrEnum):
    """What the two switches of a PWM leg do, by the word contract.toml has for it."""

    #: The high switch follows the duty, the low one its inverse, with dead time.
    CHOP = "chop"
    #: The high switch follows the duty, the low one is off: its diode conducts.
    CHOP_HIGH = "chop_high"
    #: The high switch is on, the low one off.
    HIGH = "high"
    #: The high switch is off, the low one on.
    LOW = "low"
    #: Both are off: the phase floats.
    OFF = "off"


#: The states of several phases at one moment, in the order the phases are named.
JointLegs = tuple[PwmLeg, ...]

#: One electrical turn forward, phases U, V, W: Hall 101, 100, 110, 010, 011, 001.
SIX_STEP_FORWARD: tuple[JointLegs, ...] = (
    (PwmLeg.CHOP, PwmLeg.LOW, PwmLeg.OFF),
    (PwmLeg.CHOP, PwmLeg.OFF, PwmLeg.LOW),
    (PwmLeg.OFF, PwmLeg.CHOP, PwmLeg.LOW),
    (PwmLeg.LOW, PwmLeg.CHOP, PwmLeg.OFF),
    (PwmLeg.LOW, PwmLeg.OFF, PwmLeg.CHOP),
    (PwmLeg.OFF, PwmLeg.LOW, PwmLeg.CHOP),
)

#: One electrical turn backward: the Hall states the other way round, 101, 001,
#: 011, 010, 110, 100, and at each the driven and the low phase swapped.
SIX_STEP_BACKWARD: tuple[JointLegs, ...] = (
    (PwmLeg.LOW, PwmLeg.CHOP, PwmLeg.OFF),
    (PwmLeg.OFF, PwmLeg.CHOP, PwmLeg.LOW),
    (PwmLeg.CHOP, PwmLeg.OFF, PwmLeg.LOW),
    (PwmLeg.CHOP, PwmLeg.LOW, PwmLeg.OFF),
    (PwmLeg.OFF, PwmLeg.LOW, PwmLeg.CHOP),
    (PwmLeg.LOW, PwmLeg.OFF, PwmLeg.CHOP),
)
