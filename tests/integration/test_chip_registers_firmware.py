"""The registers of a simulated chip, from a test (circuit simulation, stage F).

blinky carries an MCP23008 on I2C at 0x20 and lights ``LED_MCP`` (GP0) by
writing the output latch OLAT every 500 ms (``mcp_led.c``). Its registers
are described by the SVD file looper-rt ships and read by peek; every access
of the firmware is in their history with the line that made it, and a
test's write is a fault that it undoes.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator

import pytest

import looper
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "blinky" / "looper.toml"


@pytest.fixture(scope="module")
def simulation() -> Iterator[looper.Simulation]:
    """blinky, run long enough for the latch to have been written twice."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with run_alone(DEFINITION, virtual=True) as started:
        started.advance(1.3)
        yield started


def test_the_expander_is_a_peripheral_and_the_mcu_is_not_simulated(
    simulation: looper.Simulation,
) -> None:
    registers = simulation.registers()

    expander = next(one for one in registers.peripherals if one.name == "MCP23008")
    assert registers.available and registers.source_text.startswith("Simulation · ")
    assert registers.not_simulated_text.startswith("Not simulated")
    assert expander.place_text.endswith(" 0x20")
    assert "OLAT" in {register.name for register in expander.registers}


def test_the_latch_reads_what_the_led_shows(simulation: looper.Simulation) -> None:
    olat = simulation.registers().read("MCP23008.OLAT")

    gp0 = olat.field("GP0")
    assert olat.read and not olat.poked
    assert gp0.chain_text == f"pin LED_MCP {'high' if gp0.value else 'low'}"


def test_the_firmware_s_writes_come_with_their_line(simulation: looper.Simulation) -> None:
    history = simulation.registers().history("MCP23008.OLAT", writes_only=True, most=2)

    assert len(history.accesses) == 2 and history.total >= 2
    newest = history.accesses[0]
    assert newest.text.startswith("MCP23008 OLAT ← 0x")
    assert newest.transfer_text.startswith("I2C1 0x20 W 0A ")
    assert {
        access.site.path.replace("\\", "/").rsplit("/", 1)[-1]
        for access in history.accesses
        if access.site
    } == {"mcp_led.c"}


def test_a_poke_is_marked_in_the_value_and_the_history_and_undone(
    simulation: looper.Simulation,
) -> None:
    registers = simulation.registers()
    before = registers.read("MCP23008.IODIR").raw

    with registers.poke("MCP23008.IODIR", before ^ 0x80):
        poked = registers.read("MCP23008.IODIR")
        newest = registers.history("MCP23008.IODIR").accesses[0]

    after = registers.read("MCP23008.IODIR")
    assert poked.poked and poked.raw == before ^ 0x80
    assert poked.poke_text.startswith("Written by you at ")
    assert newest.poked and newest.transfer_text == "poke by you (fault injection)"
    assert newest.site is None
    assert not after.poked and after.raw == before


def test_a_value_too_wide_for_the_register_is_refused(simulation: looper.Simulation) -> None:
    with pytest.raises(looper.SimulationRefusedError, match="does not fit"):
        simulation.registers().poke("MCP23008.OLAT", 0x100)
