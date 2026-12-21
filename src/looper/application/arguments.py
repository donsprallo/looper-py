"""Checks of the numbers a caller hands to the public API, before a request is built.

Without them a negative contact, a NaN time or a ``since`` below zero reaches
the contract's unsigned fields, and protobuf answers with a bare
``ValueError: Value out of range`` that names nothing. Here the sentence names
the argument and says what it may be.
"""

from __future__ import annotations

import math

MICROSECONDS_PER_SECOND = 1_000_000


class InvalidArgumentError(ValueError):
    """A number given to the library is not one the simulation can take.

    A kind of `ValueError`, so code that caught the old raw error still does.
    """


def whole_number(name: str, value: int, *, minimum: int = 0) -> int:
    """`value` when it is a whole number of at least `minimum`.

    Raises:
        InvalidArgumentError: Naming `name`, for anything else.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise InvalidArgumentError(f"{name} must be a whole number, not {value!r}")
    if value < minimum:
        raise InvalidArgumentError(f"{name} must be {minimum} or more, not {value}")
    return value


def finite_seconds(name: str, value: float) -> float:
    """`value` when it is a finite number of simulated seconds, zero or more.

    Raises:
        InvalidArgumentError: Naming `name`, for NaN, infinity or a negative.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InvalidArgumentError(f"{name} must be a number of seconds, not {value!r}")
    if not math.isfinite(value):
        raise InvalidArgumentError(f"{name} must be a finite number of seconds, not {value}")
    if value < 0:
        raise InvalidArgumentError(f"{name} must be 0 or more seconds, not {value}")
    return float(value)


def microseconds_of(name: str, value: float) -> int:
    """`value` seconds as whole microseconds, once `finite_seconds` accepted it."""
    return round(finite_seconds(name, value) * MICROSECONDS_PER_SECOND)
