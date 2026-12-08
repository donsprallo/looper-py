"""The call-site part of the scripted inspector: named lines, and the asks written down."""

from __future__ import annotations

from collections.abc import Iterable

from looper.application.ports import SimulationRefusedError
from looper.domain.model.call_sites import CallSite, PinChange


class ScriptedCallSites:
    """Names call sites from a fixed table, and writes down which were asked."""

    def __init__(self) -> None:
        self.call_site_lines: dict[int, CallSite] = {}
        self.call_site_asks: list[tuple[int, ...]] = []
        self.call_sites_refusal: str | None = None
        self.pin_changes: tuple[PinChange, ...] = ()

    def resolve_call_sites(self, call_sites: Iterable[int]) -> tuple[CallSite, ...]:
        asked = tuple(call_sites)
        self.call_site_asks.append(asked)
        if self.call_sites_refusal is not None:
            raise SimulationRefusedError(self.call_sites_refusal)
        return tuple(self.call_site_lines[one] for one in asked if one in self.call_site_lines)
