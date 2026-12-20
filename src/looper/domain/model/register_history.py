"""Who read and wrote a simulated chip's registers, and when (circuit simulation, stage F).

Every bus transfer to a chip with a register file is recorded with the
registers it reached, at its simulated time and with the firmware's line
that made it. The server names every access (``OLATA ← 0x40``), what it
changed (``GP6 0 → 1``) and what a write caused after it -- the chip's pins,
and through a switch network the elements they control.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, replace

from looper.domain.model.call_sites import CallSite


@dataclass(frozen=True)
class CausedStep:
    """One step of what a register write caused.

    Attributes:
        sim_us: When it happened.
        text: ``pin GPA6 high``, ``U7 ULN2803 ch 7 on``, ``K3.7 closed``.
        pin_id: The pin, when the step is one.
        network: With `element`, the switch element, when the step is one.
        element: The element of `network`.
    """

    sim_us: int
    text: str
    pin_id: int | None = None
    network: str = ""
    element: str = ""


@dataclass(frozen=True)
class RegisterAccess:
    """One read or write of a register.

    Attributes:
        sim_us: When it happened.
        register_id: Which register of the map.
        value: What was read or written.
        write: A write; otherwise a read.
        call_site: The firmware's call that made it; 0 for a poke.
        event_seq: The exchange it belongs to in the event stream.
        text: ``OLATA ← 0x40``.
        poked: Written by a test or a window, not by the firmware.
        change_text: The fields it changed, ``GP6 0 → 1``; empty for a read
            or a write that changed nothing.
        transfer_text: The bus transfer it was part of, ``I2C1 0x20 W 0A 40``;
            a poke: ``poke by you (fault injection)``.
        caused: What a write caused, step by step.
        site: The line behind `call_site`, when the build names it.
    """

    sim_us: int
    register_id: int
    value: int
    write: bool
    call_site: int = 0
    event_seq: int = 0
    text: str = ""
    poked: bool = False
    change_text: str = ""
    transfer_text: str = ""
    caused: tuple[CausedStep, ...] = ()
    site: CallSite | None = None


@dataclass(frozen=True)
class RegisterHistory:
    """The accesses in a stretch of simulated time, newest first.

    Attributes:
        accesses: The newest ones, as many as were asked for.
        total: How many the stretch holds, beyond those.
        summary_text: ``newest first · U3 · 96 of 214``.
        empty_text: Why there is none, ``No access to OLATA since 0.000 s.``
    """

    accesses: tuple[RegisterAccess, ...] = ()
    total: int = 0
    summary_text: str = ""
    empty_text: str = ""

    @property
    def writes(self) -> tuple[RegisterAccess, ...]:
        """The writes among the accesses, newest first."""
        return tuple(access for access in self.accesses if access.write)

    def with_sites(self, sites: Mapping[int, CallSite]) -> RegisterHistory:
        """The history with every access's line, where `sites` names its call site."""
        named = tuple(replace(access, site=sites.get(access.call_site)) for access in self.accesses)
        return replace(self, accesses=named)
