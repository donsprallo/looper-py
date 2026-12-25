"""The signals of a DBC as channels, on the fixture gateway (looper-srv#42).

A press of BUTTON sends the set point 0x220, one step above 21.0 degC.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator
from pathlib import Path

import pytest

import looper
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "gateway" / "looper.toml"
DBC = """VERSION ""
BU_: Gateway
BO_ 544 SetpointRequest: 2 Gateway
 SG_ Setpoint : 0|16@1- (0.1,0) [5|35] "degC" Vector__XXX
"""
NAME = "SetpointRequest.Setpoint"


@pytest.fixture
def simulation() -> Iterator[looper.Simulation]:
    """The gateway on a halted clock."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with run_alone(DEFINITION, virtual=True) as started:
        yield started


@pytest.fixture
def dbc(tmp_path: Path) -> Path:
    path = tmp_path / "gateway.dbc"
    path.write_text(DBC, encoding="utf-8")
    return path


def test_a_signal_is_expected_as_a_channel(simulation: looper.Simulation, dbc: Path) -> None:
    decoder = simulation.add_bus_decoder("CAN1", dbc)
    signal = simulation.channel(NAME)
    assert (signal.is_silent, decoder.channel_ids) == (True, (signal.channel_id,))

    simulation.toggle_pin(simulation.pin("BUTTON").pin_id)
    check = simulation.expect()
    check.channel(signal.channel_id, NAME).reaches(21.5)
    report = check.evaluate(for_seconds=0.1)

    assert report, report.summary
    now = simulation.channel(NAME)
    assert (now.value, now.unit, now.bus_signal.decimals if now.bus_signal else None) == (
        21.5,
        "degC",
        1,
    )


def test_a_changed_file_is_read_anew_and_a_refused_one_changes_nothing(
    simulation: looper.Simulation, dbc: Path
) -> None:
    old = simulation.add_bus_decoder("CAN1", dbc)
    with pytest.raises(looper.SimulationRefusedError, match="prefix"):
        simulation.add_bus_decoder("CAN1", dbc)

    dbc.write_text(DBC.replace("SG_ Setpoint", "SG_ Wanted"), encoding="utf-8")
    (changed,) = simulation.bus_decoders()
    with pytest.raises(looper.SimulationRefusedError):
        simulation.add_bus_decoder("CAN1", dbc.with_name("none.dbc"), replaces=old)
    new = simulation.add_bus_decoder("CAN1", dbc, replaces=old)

    assert changed.state is looper.DecoderState.FILE_CHANGED
    assert simulation.bus_decoders() == (new,)
    assert simulation.channel("SetpointRequest.Wanted").bus_signal is not None
    simulation.remove_bus_decoder(new)
    assert not [one for one in simulation.channels() if one.bus_signal]
