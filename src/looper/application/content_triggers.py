"""Building the conditions on a bus's content and an analog level, by name (free).

A test names the bus or the channel as the firmware registered it, and the
direction as it reads on a logic analyser, ``rx`` or ``tx``; the condition
carries the numbers the server knows them by. Whether a pattern can match,
whether a channel is analog, whether a hysteresis makes sense is for the
server to say when the condition is armed.
"""

from __future__ import annotations

from looper.application.bus_naming import bus_id_named, channel_id_named
from looper.application.ports import Inspector
from looper.domain.model.content_conditions import AnalogCondition, ExchangeCondition
from looper.domain.model.directions import Crossing, Polarity

#: The directions a test may name, from the firmware's side: it sends (tx), it receives (rx).
DIRECTIONS = {
    "either": Crossing.EITHER,
    "tx": Crossing.FROM_FIRMWARE,
    "outbound": Crossing.FROM_FIRMWARE,
    "rx": Crossing.TO_FIRMWARE,
    "inbound": Crossing.TO_FIRMWARE,
}


def exchange_condition(
    inspector: Inspector,
    bus: str,
    *,
    direction: str = "either",
    contains: bytes | None = None,
    starts_with: bytes | None = None,
    address: int | None = None,
    in_response: bool = False,
) -> ExchangeCondition:
    """An exchange on `bus` whose bytes contain, or start with, a pattern.

    Raises:
        ValueError: If both `contains` and `starts_with` are given, or the
            direction is not one of `DIRECTIONS`.
        SimulationRefusedError: If the firmware registered no such bus.
    """
    if contains is not None and starts_with is not None:
        raise ValueError("give contains= or starts_with=, not both")
    pattern = contains if contains is not None else starts_with or b""
    return ExchangeCondition(
        bus_id_named(inspector, bus),
        direction=_crossing(direction),
        address=address,
        pattern=bytes(pattern),
        anywhere=contains is not None,
        in_response=in_response,
    )


def analog_condition(
    inspector: Inspector,
    channel: str,
    *,
    rises_above: float | None = None,
    falls_below: float | None = None,
    crosses: float | None = None,
    hysteresis: float = 0.0,
) -> AnalogCondition:
    """`channel` rises above, falls below, or crosses a level: exactly one of the three.

    Raises:
        ValueError: If not exactly one level is given.
        SimulationRefusedError: If the firmware registered no such channel.
    """
    levels = {
        Polarity.RISE: rises_above,
        Polarity.FALL: falls_below,
        Polarity.ANY: crosses,
    }
    given = [(direction, level) for direction, level in levels.items() if level is not None]
    if len(given) != 1:
        raise ValueError("give exactly one of rises_above=, falls_below= or crosses=")
    direction, level = given[0]
    return AnalogCondition(channel_id_named(inspector, channel), level, hysteresis, direction)


def _crossing(direction: str) -> Crossing:
    if direction not in DIRECTIONS:
        known = ", ".join(DIRECTIONS)
        raise ValueError(f"a direction is one of {known}, not {direction!r}")
    return DIRECTIONS[direction]
