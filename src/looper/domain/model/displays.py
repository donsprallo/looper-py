"""What a simulated display chip shows (looper-srv#94).

The server reads the chip's RAM and state and sends the picture as the
glass shows it: remaps, start line, scroll, all-on and invert already
applied, one byte per pixel, row after row from the top left. A test
compares pixels, or the picture as text (`DisplayFrame.text`).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DisplayEntry:
    """One display of the simulation.

    Attributes:
        name: The device's name in ``[[devices]]``: ``oled``.
        model: ``SSD1306``, as its ``component.toml`` titles it.
        width: Pixels across; 0 while it cannot be read.
        height: Rows.
        depth: Bits per pixel.
        target_text: ``SSD1306 · 128 × 64 · I2C1 0x3C``.
        unavailable_text: Why its picture cannot be read now; empty when it can.
    """

    name: str
    model: str
    width: int
    height: int
    depth: int
    target_text: str
    unavailable_text: str = ""


@dataclass(frozen=True)
class DisplayFrame:
    """One picture of a display, as its glass shows it.

    Attributes:
        name: The display's name.
        sim_us: When it was read.
        width: Pixels across.
        height: Rows.
        depth: Bits per pixel.
        pixels: ``width * height`` bytes, row after row, each 0 to ``2**depth - 1``.
        display_on: Whether the panel lights; the pixels are what it shows when it does.
        contrast: 0 to 255, as the firmware set it.
        inverted: Lit and dark swapped (already in `pixels`).
        entire_on: Every pixel lit (already in `pixels`).
        frames_written: Frames the firmware wrote, as the chip counts them.
        rows_per_byte: 8 for a RAM in pages (SSD1306), 0 for one in rows.
    """

    name: str
    sim_us: int
    width: int
    height: int
    depth: int
    pixels: bytes
    display_on: bool = True
    contrast: int = 255
    inverted: bool = False
    entire_on: bool = False
    frames_written: int = 0
    rows_per_byte: int = 0

    def __post_init__(self) -> None:
        """Refuse pixels that do not fill the picture."""
        if len(self.pixels) != self.width * self.height:
            raise ValueError(
                f"a {self.width} x {self.height} frame has {self.width * self.height} pixels, "
                f"not {len(self.pixels)}"
            )

    def pixel(self, x: int, y: int) -> int:
        """The pixel at column `x` of row `y`, from the top left."""
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise IndexError(f"({x}, {y}) lies outside the {self.width} x {self.height} display")
        return self.pixels[y * self.width + x]

    def lit(self) -> tuple[tuple[int, int], ...]:
        """Every pixel that is not dark, as ``(x, y)``, row after row."""
        return tuple(
            (index % self.width, index // self.width)
            for index, value in enumerate(self.pixels)
            if value
        )

    def text(self, lit: str = "#", dark: str = ".") -> str:
        """The picture as lines of text, one per row: ``#`` lit, ``.`` dark."""
        rows = (
            self.pixels[row * self.width : (row + 1) * self.width] for row in range(self.height)
        )
        return "\n".join("".join(lit if value else dark for value in row) for row in rows)
