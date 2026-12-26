"""A fault at an input of the simulation: a pin stuck, a sensor shorted, a wire off."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class InputFaultKind(StrEnum):
    """What is wrong at an input; `NONE` clears a fault."""

    NONE = "NONE"
    STUCK = "STUCK"
    SHORT_TO_GROUND = "SHORT_TO_GROUND"
    SHORT_TO_SUPPLY = "SHORT_TO_SUPPLY"
    OPEN = "OPEN"


@dataclass(frozen=True)
class InputFault:
    """A fault to set at a pin or an analog channel, or to clear.

    Attributes:
        kind: What is wrong.
        pin_id: The pin, or None for a channel.
        channel_id: The analog channel, or None for a pin.
        value: What the input reads, in the channel's unit; a pin 0 or 1.
            None leaves it to the server, which knows it for a short to
            ground and for an open pin with a pull.
        until_restart: Whether it ends with this simulation.
    """

    kind: InputFaultKind
    pin_id: int | None = None
    channel_id: int | None = None
    value: float | None = None
    until_restart: bool = False
