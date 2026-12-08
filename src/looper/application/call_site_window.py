"""Naming the lines that set a window's pins (free).

The event stream carries each pin change's line as a call site, an address
the server names on request. Only the call sites of the pins an
expectation is about are named, each once, after the window has passed.

A server says in its description whether it names call sites. Without
that, a test is refused with a sentence that says what is missing, rather
than failing on an unknown call.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from looper.application.ports import Inspector
from looper.application.pulses import require
from looper.domain.model.call_sites import UNKNOWN_CALL_SITE, CallSite, PinChange

#: The capability, as `Description.capabilities` names it.
CALL_SITES_CAPABILITY = "call_sites"

#: Why a test cannot ask which line set a pin on this server.
NO_CALL_SITES = (
    "this server does not name the lines that set a pin (CAPABILITY_CALL_SITES): "
    "run a looper-srv that knows ResolveCallSites"
)


def call_sites_by_address(inspector: Inspector, call_sites: Iterable[int]) -> dict[int, CallSite]:
    """The line of each call site the build can name, by its address; 0 is never asked."""
    wanted = sorted({site for site in call_sites if site != UNKNOWN_CALL_SITE})
    if not wanted:
        return {}
    return {site.call_site: site for site in inspector.resolve_call_sites(wanted)}


class CallSiteWindow:
    """The pins whose lines one window's expectations are about, named after it."""

    def __init__(self, inspector: Inspector) -> None:
        self._inspector = inspector
        self._pin_names: list[str] = []

    def wants_pin(self, name: str) -> None:
        """Have the window name the lines that set this pin."""
        if name not in self._pin_names:
            self._pin_names.append(name)

    def begin(self) -> None:
        """Check that the server names call sites, when an expectation needs it.

        Raises:
            SimulationRefusedError: If it does not.
        """
        if self._pin_names:
            require(self._inspector.describe(), CALL_SITES_CAPABILITY, NO_CALL_SITES)

    def observed(self, changes: tuple[PinChange, ...]) -> dict[str, Any]:
        """The window's changes of the wanted pins and their lines, for `Observation`."""
        if not self._pin_names:
            return {}
        pin_ids = {pin.name: pin.pin_id for pin in self._inspector.read_pins()}
        wanted = {pin_ids[name] for name in self._pin_names if name in pin_ids}
        own = tuple(change for change in changes if change.pin_id in wanted)
        sites = call_sites_by_address(self._inspector, (change.call_site for change in own))
        return {"pin_changes": own, "pin_ids": pin_ids, "call_sites": sites}
