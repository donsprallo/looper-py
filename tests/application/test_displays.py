"""A simulation's displays through the port (looper-srv#94)."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import Simulation, SimulationRefusedError


def test_the_displays_are_listed_with_their_place() -> None:
    simulation = Simulation(ScriptedInspector())

    (oled,) = simulation.displays()

    assert (oled.name, oled.target_text) == ("oled", "SSD1306 · 4 × 2 · I2C1 0x3C")


def test_a_display_is_read_by_its_name_and_an_unknown_one_is_refused() -> None:
    inspector = ScriptedInspector()
    simulation = Simulation(inspector)

    frame = simulation.display("oled")

    assert frame.text() == "##..\n..##"
    assert (frame.contrast, frame.rows_per_byte) == (0x40, 8)
    with pytest.raises(SimulationRefusedError, match="The displays are: oled"):
        simulation.display("tft")
    assert inspector.displays_asked == ["oled", "tft"]
