"""Which way something goes: a pin's edge, a message across a bus.

Apart from the conditions that use them, so that every module of
conditions can name them without importing another.
"""

from __future__ import annotations

from enum import IntEnum, StrEnum


class Polarity(StrEnum):
    """Which edges of a pin count, or which way a level is crossed."""

    RISE = "rise"
    FALL = "fall"
    ANY = "any"


class Crossing(IntEnum):
    """Which way a message crosses a bus, from the firmware's side."""

    EITHER = 0
    FROM_FIRMWARE = 1
    TO_FIRMWARE = 2
