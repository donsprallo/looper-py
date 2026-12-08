"""Conditions on a bus's content, an analog level, and one after another (free, also for triggers).

The simulation looks at the bytes of every exchange and at every value the
firmware sees on an analog channel, and fires at the exact simulated
instant one matches. Its refusals -- a pattern longer than it looks at, a
channel that is not analog -- come as the server's sentences.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from looper.domain.model.directions import Crossing, Polarity

if TYPE_CHECKING:
    from looper.domain.model.triggers import TriggerCondition


@dataclass(frozen=True)
class ExchangeCondition:
    """An exchange on a bus whose content matches.

    Named apart from `looper.Exchange`, the exchange the stream recorded.

    The positional order is the one looper-srv's pytest export writes.

    Attributes:
        bus_id: The bus.
        query: The filter as written, for the server's description only.
        direction: From the firmware (tx), to it (rx), or either.
        address: The identifier, or the address on I2C and SPI; None for every address.
        address_mask: The address's bits that count; 0 for all.
        extended: A 29 bit CAN identifier.
        pattern: The bytes looked for; empty for any.
        pattern_mask: The pattern's bits that count, byte by byte; empty for all.
        anywhere: The pattern anywhere in the payload, not only at its start.
        in_response: Look at the response, such as an I2C read's data, not the payload.
    """

    bus_id: int
    query: str = ""
    direction: Crossing = Crossing.EITHER
    address: int | None = None
    address_mask: int = 0
    extended: bool = False
    pattern: bytes = b""
    pattern_mask: bytes = b""
    anywhere: bool = False
    in_response: bool = False


@dataclass(frozen=True)
class AnalogCondition:
    """An analog channel crosses a level, with hysteresis.

    Looked at whenever the firmware sees a value: when it reads an input,
    writes an output, or a client or chain sets it.

    Attributes:
        channel_id: The channel.
        level: The level, in the channel's unit.
        hysteresis: How far back past the level the value must go before it
            counts again; 0 or more.
        direction: RISE fires rising above the level, FALL falling below it,
            ANY on both.
    """

    channel_id: int
    level: float
    hysteresis: float = 0.0
    direction: Polarity = Polarity.RISE


@dataclass(frozen=True)
class SequenceCondition:
    """One condition, then another within a window -- or, asked so, not the other.

    Named apart from `looper.Sequence`, the chain's sequence of steps. The
    positional order is the one looper-srv's pytest export writes.

    Attributes:
        first: The condition that opens the window.
        second: The condition looked for in the window.
        within_us: How long the window stays open; 0 for no limit.
        second_absent: Fire when the window passes without `second`.
    """

    first: TriggerCondition
    second: TriggerCondition
    within_us: int = 0
    second_absent: bool = False
