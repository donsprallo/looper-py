"""A simulation's chips' registers through the port: history with lines, poke and undo (stage F)."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import (
    CallSite,
    Peripheral,
    PeripheralRegister,
    RegisterMap,
    Simulation,
    SimulationRefusedError,
)

#: blinky's MCP23008, as a simulation describes it.
EXPANDER_MAP = RegisterMap(
    source_text="Simulation · 1 chip · 2 registers",
    not_simulated_text="Not simulated: the firmware runs natively against its HAL.",
    peripherals=(
        Peripheral(
            "MCP23008",
            "MCP23x08",
            0x20,
            registers=(PeripheralRegister(0, "IODIR", 0x00), PeripheralRegister(1, "OLAT", 0x0A)),
            place_text="I2C1 0x20",
        ),
    ),
)

#: The line of mcp_led.c that writes the latch.
LED_LINE = CallSite(
    0x0800_1234, "src/mcp_led.c", 41, "mcp_led_set", "mcp_led.c:41 in mcp_led_set()"
)


def _simulation() -> tuple[Simulation, ScriptedInspector]:
    inspector = ScriptedInspector()
    inspector.register_map = EXPANDER_MAP
    inspector.call_site_lines = {LED_LINE.call_site: LED_LINE}
    return Simulation(inspector), inspector


def test_the_map_says_the_mcu_s_own_peripherals_are_not_simulated() -> None:
    simulation, _ = _simulation()

    registers = simulation.registers()

    assert registers.not_simulated_text.startswith("Not simulated")
    assert registers.peripherals[0].place_text == "I2C1 0x20"


def test_a_register_s_history_names_the_line_that_wrote_it() -> None:
    simulation, inspector = _simulation()

    history = simulation.registers().history("MCP23008.OLAT", writes_only=True, since_s=0.5)

    window = inspector.history_windows[0]
    assert (tuple(window.register_ids), window.from_us, window.writes_only) == ((1,), 500_000, True)
    newest = history.accesses[0]
    assert newest.site == LED_LINE and newest.caused[0].text == "pin LED_MCP high"
    assert history.accesses[1].site is None
    assert inspector.call_site_asks == [(0x0800_1234,)]
    assert len(history.writes) == 2


def test_a_chip_s_name_asks_for_every_register_of_it_and_nothing_for_all() -> None:
    simulation, inspector = _simulation()

    simulation.registers().history("MCP23008", until_s=2.0, most=10)
    simulation.registers().history()

    first, everything = inspector.history_windows
    assert (tuple(first.register_ids), first.to_us, first.most) == ((0, 1), 2_000_000, 10)
    assert tuple(everything.register_ids) == ()


def test_an_unknown_chip_says_which_there_are() -> None:
    simulation, _ = _simulation()

    with pytest.raises(KeyError, match="MCP23008"):
        simulation.registers().history("U3 MCP23017")


def test_a_poke_is_undone_at_the_end_of_its_block() -> None:
    simulation, inspector = _simulation()

    with simulation.registers().poke("MCP23008.OLAT", 0x40):
        assert inspector.pokes == [(1, 0x40)] and inspector.undone == []

    assert inspector.undone == [1]


def test_a_poke_is_undone_by_name_too() -> None:
    simulation, inspector = _simulation()
    registers = simulation.registers()

    registers.poke("MCP23008.IODIR", 0x00)
    registers.undo("MCP23008.IODIR")

    assert inspector.undone == [0]


def test_a_value_that_does_not_fit_is_refused_in_the_server_s_words() -> None:
    simulation, _ = _simulation()

    with pytest.raises(SimulationRefusedError, match="does not fit"):
        simulation.registers().poke("MCP23008.OLAT", 0x100)


def test_a_board_refuses_the_history() -> None:
    simulation, inspector = _simulation()
    inspector.chip_register_refusal = "ReadRegisterHistory answers in a simulation."

    with pytest.raises(SimulationRefusedError, match="in a simulation"):
        simulation.registers().history("MCP23008.OLAT")
