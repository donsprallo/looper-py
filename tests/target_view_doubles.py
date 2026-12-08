"""The lane A part of the scripted inspector (looper-srv#10, #12): watch formats and a footprint."""

from __future__ import annotations

from dataclasses import replace

from looper.application.ports import SimulationRefusedError
from looper.domain.model.footprint import Footprint, Region
from looper.domain.model.variables import Watch, WatchFormat

#: A footprint whose RAM is over its budget and whose flash fits.
OVER_RAM = Footprint(
    available=True,
    regions=(
        Region(
            "FLASH",
            0x0800_0000,
            65_536,
            23_962,
            "23.4 kB of 64 kB",
            365,
            900,
            "ok",
            "within the budget of 90 %",
        ),
        Region(
            "RAM",
            0x2000_0000,
            20_480,
            17_612,
            "17.2 kB of 20 kB",
            859,
            800,
            "over",
            "over the budget of 80 % by 1.2 kB",
        ),
    ),
    summary_text="FLASH 23.4 kB of 64 kB (36.5 %) · RAM 17.2 kB of 20 kB (85.9 %)",
)


class ScriptedTargetViews:
    """Writes a watch in the format asked, as its type allows, and answers a fixed footprint."""

    watches: list[Watch]

    def __init__(self) -> None:
        self.footprint = Footprint(
            available=False, unavailable_text="No cross ELF: name it in looper.toml."
        )
        self.format_asks: list[tuple[int, WatchFormat]] = []

    def format_watch(self, channel_id: int, format: WatchFormat) -> Watch:  # noqa: A002 - the contract's word
        self.format_asks.append((channel_id, format))
        at = next(
            (index for index, one in enumerate(self.watches) if one.channel_id == channel_id), None
        )
        if at is None:
            raise SimulationRefusedError("There is no watch of that number.")
        watch = self.watches[at]
        if format == "char" and watch.byte_width != 1:
            raise SimulationRefusedError(
                f"'char' needs an 8-bit integer; {watch.path} is {8 * watch.byte_width} bits."
            )
        shown = replace(watch, format=format, display_value=f"{format} of {watch.value:g}")
        self.watches[at] = shown
        return shown

    def read_footprint(self) -> Footprint:
        return self.footprint
