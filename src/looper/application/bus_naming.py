"""A bus named as the firmware registered it, to the number the server knows it by.

Shared by the parts of `Simulation` that take a bus by name -- the bench and
the breakouts -- so that each refuses an unknown name with the same sentence.
"""

from __future__ import annotations

from looper.application.ports import Inspector, SimulationRefusedError


def bus_id_named(inspector: Inspector, name: str) -> int:
    """The id of the bus the firmware calls `name`.

    Raises:
        SimulationRefusedError: If there is none; the message lists the names there are.
    """
    buses = inspector.read_buses()
    for bus in buses:
        if bus.name == name:
            return bus.bus_id
    known = ", ".join(sorted(bus.name for bus in buses)) or "none at all"
    raise SimulationRefusedError(f"the firmware registered no bus named {name!r}; it has {known}")
