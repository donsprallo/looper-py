"""Faults at the simulation's inputs, from a test.

``simulation.inputs`` holds an input at what a broken wire, a short or a
jammed button gives it, whatever a signal graph, a signal or a drive says.
A fault is the session's: it lasts until cleared, through resets and
restarts, or until the next restart when asked.
"""

from __future__ import annotations

from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model.input_faults import InputFault, InputFaultKind
from looper.domain.model.readings import Channel, Pin


class Inputs:
    """The pins and analog channels the firmware reads."""

    def __init__(self, inspector: Inspector) -> None:
        self._inspector = inspector

    def set_fault(
        self,
        name: str | Pin | Channel,
        kind: InputFaultKind | str,
        *,
        value: float | None = None,
        until_restart: bool = False,
    ) -> None:
        """Set a fault at an input, in place of the one it had.

        ``set_fault("POT", "SHORT_TO_GROUND")`` makes the firmware read 0.
        A channel ``STUCK``, ``SHORT_TO_SUPPLY`` or ``OPEN`` needs `value`,
        in the channel's unit; a pin ``STUCK`` needs 0 or 1, and one
        ``OPEN`` goes to its pull where the simulation knows it. Setting or
        clearing a fault puts the signal graph in again: what it remembers
        stays, but a unit delay and a state model begin their steps anew.

        Args:
            name: The pin or channel, as the firmware calls it, or the pin
                or channel itself where two share a name.
            kind: ``STUCK``, ``SHORT_TO_GROUND``, ``SHORT_TO_SUPPLY`` or ``OPEN``.
            value: What the input reads with the fault.
            until_restart: Whether it ends with this simulation.

        Raises:
            ValueError: If `kind` is no fault, or a pin and a channel share the name.
            SimulationRefusedError: If there is no such input, or it can
                have no such fault; the message is the server's sentence.
        """
        pin_id, channel_id = self._input(name)
        fault = InputFault(_kind(kind), pin_id, channel_id, value, until_restart)
        self._inspector.set_input_fault(fault)

    def clear_fault(self, name: str | Pin | Channel) -> None:
        """Take the fault of an input away; one without a fault stays as it is.

        The input goes back to the graph or the signal that drives it, and
        a pin to the last level it was given.

        Raises:
            ValueError: If a pin and a channel share the name.
            SimulationRefusedError: If there is no such input.
        """
        pin_id, channel_id = self._input(name)
        self._inspector.set_input_fault(InputFault(InputFaultKind.NONE, pin_id, channel_id))

    def _input(self, name: str | Pin | Channel) -> tuple[int | None, int | None]:
        """The pin's number or the channel's, whichever the name is."""
        if isinstance(name, Pin):
            return name.pin_id, None
        if isinstance(name, Channel):
            return None, name.channel_id
        pins, channels = self._inspector.read_pins(), self._inspector.read_channels()
        named_pins = [pin.pin_id for pin in pins if pin.name == name]
        named_channels = [channel.channel_id for channel in channels if channel.name == name]
        if named_pins and named_channels:
            raise ValueError(
                f"a pin and a channel are called {name}: pass simulation.pin({name!r}) "
                f"or simulation.channel({name!r})"
            )
        if named_pins:
            return named_pins[0], None
        if named_channels:
            return None, named_channels[0]
        names = [pin.name for pin in pins] + [channel.name for channel in channels]
        known = ", ".join(names) or "none"
        raise SimulationRefusedError(f"there is no input called {name}; there are: {known}")


def _kind(kind: InputFaultKind | str) -> InputFaultKind:
    try:
        named = InputFaultKind(str(kind).upper())
    except ValueError:
        named = InputFaultKind.NONE
    if named is InputFaultKind.NONE:
        raise ValueError(
            f"{kind} is no fault: write STUCK, SHORT_TO_GROUND, SHORT_TO_SUPPLY or OPEN"
        )
    return named
