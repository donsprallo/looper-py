"""Pin wires between the devices of a bench: one output to one input, after a declared delay (Pro).

A wire has a direction; there and back are two wires. Which pins fit, what
a delay costs the bench and how a wire reads are the server's to say, so
every text here is the server's (bench stage 2, L2-3).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class JoinPinChoice:
    """One pin of another server that a wire at this device's pin could end or start at.

    Attributes:
        pin_id: Its number on the other device.
        label: ``IGN``.
        is_input: Whether it is an input; a wire from an output ends at one.
        preselected: The one that fits first: the same label, else the first.
        reason_text: Why it does not fit, ``an output: a wire ends at an
            input``, ``driven by the signal graph``; empty when it fits.
    """

    pin_id: int
    label: str
    is_input: bool = False
    preselected: bool = False
    reason_text: str = ""

    @property
    def fits(self) -> bool:
        """Whether the server lets a wire end or start at it."""
        return not self.reason_text


@dataclass(frozen=True)
class BenchPinWire:
    """One wire of the bench at this device, as its server sees it.

    Attributes:
        join: Its name in the bench file, ``HEAT_REQ_IGN``.
        from_device: The device whose output drives it.
        from_pin_id: That output's number.
        from_pin: ``HEAT_REQ``.
        to_device: The device whose input follows it.
        to_pin_id: That input's number.
        to_pin: ``IGN``.
        delay_us: How much later the input follows, in simulated microseconds.
        delay_text: ``+50 µs``.
        outgoing: Whether it starts at this device.
        level_text: The level it carries now, ``high`` or ``low``.
        edges: How many edges it carried.
        text: At the sender ``HEAT_REQ → gateway · IGN · +50 µs``, at the
            receiver ``IGN ← thermostat · HEAT_REQ · +50 µs``.
        hover_text: ``thermostat's HEAT_REQ drives gateway's IGN 50 µs later
            · 212 edges · last 4 ms ago``.
    """

    join: str
    from_device: str = ""
    from_pin_id: int = 0
    from_pin: str = ""
    to_device: str = ""
    to_pin_id: int = 0
    to_pin: str = ""
    delay_us: int = 0
    delay_text: str = ""
    outgoing: bool = False
    level_text: str = ""
    edges: int = 0
    text: str = ""
    hover_text: str = ""
