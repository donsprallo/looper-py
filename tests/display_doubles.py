"""The display chips' part of the scripted inspector (looper-srv#94)."""

from __future__ import annotations

from looper.application.ports import SimulationRefusedError
from looper.domain.model.displays import DisplayEntry, DisplayFrame

#: A 4 x 2 display: the top row lit on the left half, the bottom row on the right.
OLED_FRAME = DisplayFrame(
    name="oled",
    sim_us=10_000,
    width=4,
    height=2,
    depth=1,
    pixels=bytes([1, 1, 0, 0, 0, 0, 1, 1]),
    contrast=0x40,
    frames_written=1,
    rows_per_byte=8,
)

OLED_ENTRY = DisplayEntry("oled", "SSD1306", 4, 2, 1, "SSD1306 · 4 × 2 · I2C1 0x3C")


class ScriptedDisplays:
    """One display, and the names a test asked for."""

    def __init__(self) -> None:
        self.display_frames = {"oled": OLED_FRAME}
        self.displays_asked: list[str] = []

    def observe_displays(self) -> tuple[DisplayEntry, ...]:
        return (OLED_ENTRY,)

    def read_display(self, name: str) -> DisplayFrame:
        self.displays_asked.append(name)
        if name not in self.display_frames:
            raise SimulationRefusedError(f"No display is called '{name}'. The displays are: oled.")
        return self.display_frames[name]
