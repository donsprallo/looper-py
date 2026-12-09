"""A bus or a channel named as the firmware registered it, to the number the server knows it by.

Shared by the parts of `Simulation` that take a bus or a channel by name --
the bench, the breakouts, the content triggers -- so that each refuses an
unknown name with the same sentence.
"""

from __future__ import annotations

from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model.readings import Bus


def bus_id_named(inspector: Inspector, name: str) -> int:
    """The id of the bus the firmware calls `name`.

    Raises:
        SimulationRefusedError: If there is none; the message lists the names there are.
    """
    return bus_named(inspector, name).bus_id


def bus_named(inspector: Inspector, name: str) -> Bus:
    """The bus the firmware calls `name`.

    Raises:
        SimulationRefusedError: If there is none; the message lists the names there are.
    """
    buses = inspector.read_buses()
    for bus in buses:
        if bus.name == name:
            return bus
    known = ", ".join(sorted(bus.name for bus in buses)) or "none at all"
    raise SimulationRefusedError(f"the firmware registered no bus named {name!r}; it has {known}")


def channel_id_named(inspector: Inspector, name: str) -> int:
    """The id of the analog channel the firmware calls `name`.

    Raises:
        SimulationRefusedError: If there is none; the message lists the names there are.
    """
    channels = inspector.read_channels()
    for channel in channels:
        if channel.name == name:
            return channel.channel_id
    known = ", ".join(sorted(channel.name for channel in channels)) or "none at all"
    raise SimulationRefusedError(
        f"the firmware registered no channel named {name!r}; it has {known}"
    )
