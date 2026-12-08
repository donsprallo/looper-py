"""The things one can expect of the lines of code that caused events (free).

The event stream carries the firmware's line of every pin change it made,
as a call site the server names. A check compares those lines with the
one a test expects, and the report says, in the server's words, which
lines it found instead.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from looper.domain.checks.check import Check
from looper.domain.model import Observation, Outcome
from looper.domain.model.call_sites import CallSite, PinChange

#: What the report says of a change whose line nobody could name.
UNKNOWN_LINE = "an unknown line"


@dataclass(frozen=True)
class SetFrom(Check):
    """Every change the firmware made to a pin was set from one line, and there is one at all.

    Attributes:
        name: The pin, by the name the firmware registered.
        path: The source file, as its name (``app.c``) or the end of its path.
        line: The line in it.
    """

    name: str
    path: str
    line: int

    def evaluate(self, observed: Observation) -> Outcome:
        """Name the line of every firmware change of the pin and compare each with the one asked."""
        expected = f"every change set from {self.path}:{self.line}"
        pin_id = observed.pin_ids.get(self.name)
        if pin_id is None:
            known = ", ".join(sorted(observed.pin_ids)) or "none at all"
            seen = f"no pin named {self.name!r}; the firmware registered {known}"
            return Outcome(self.name, expected, seen, met=False)
        changes = _firmware_changes(observed.pin_changes, pin_id)
        if not changes:
            return Outcome(self.name, expected, "the firmware did not change it", met=False)
        sites = [observed.call_sites.get(change.call_site) for change in changes]
        met = all(site is not None and site.lies_on(self.path, self.line) for site in sites)
        return Outcome(self.name, expected, _places_text(sites), met=met)


def _firmware_changes(changes: tuple[PinChange, ...], pin_id: int) -> list[PinChange]:
    return [change for change in changes if change.pin_id == pin_id and change.by_firmware]


def _places_text(sites: list[CallSite | None]) -> str:
    """``4 changes, all from app.c:73 in led_toggle()``, or each line with its count."""
    places = Counter(_place_of(site) for site in sites)
    if len(places) == 1:
        place = next(iter(places))
        return f"{_changes(len(sites))}, all from {place}"
    counted = ", ".join(f"{place} ({count})" for place, count in places.most_common())
    return f"{_changes(len(sites))}, from {counted}"


def _place_of(site: CallSite | None) -> str:
    if site is None:
        return UNKNOWN_LINE
    return site.place_text or f"{site.path}:{site.line}"


def _changes(count: int) -> str:
    return "1 change" if count == 1 else f"{count} changes"
