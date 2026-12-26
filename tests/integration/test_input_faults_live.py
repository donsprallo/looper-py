"""Faults at the inputs from a test, against looper-srv and firmware that reads them.

ADC1 of dma_firmware scans AIN0 by circular DMA every millisecond, and each
half of its buffer is averaged into ``adc_mean``: the fault has to reach the
buffer, not only the channel. blinky's LED blinks fast while its button is
pressed, which is low.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them. ``LOOPER_FIXTURES`` points at the fixtures elsewhere.
"""

from __future__ import annotations

import shutil

import pytest

import looper
from looper.domain.model.requests import Signal
from server_under_test import FIXTURES, run_alone

DMA_FIRMWARE = FIXTURES / "dma_firmware" / "looper.toml"
BLINKY = FIXTURES / "blinky" / "looper.toml"

pytestmark = [
    pytest.mark.skipif(not DMA_FIRMWARE.is_file(), reason=f"no fixture at {DMA_FIRMWARE}"),
    pytest.mark.skipif(
        shutil.which("gcc") is None and shutil.which("clang") is None,
        reason="no C compiler on PATH",
    ),
]


def test_a_short_reaches_the_firmware_through_dma_and_the_signal_comes_back() -> None:
    with run_alone(DMA_FIRMWARE, virtual=True) as simulation:
        simulation.advance(0.002)
        mean = next(one for one in simulation.variables() if one.path == "adc_mean")
        watch = simulation.watch_variable(mean.variable_id)

        def averaged() -> float:
            """The mean of a half converted wholly after the last change."""
            simulation.advance(0.04)
            (now,) = [one for one in simulation.watches() if one.channel_id == watch.channel_id]
            return float(now.value)

        simulation.apply_signal(0, Signal(offset=1.65))
        healthy = averaged()
        simulation.inputs.set_fault("AIN0", "SHORT_TO_GROUND")
        shorted = averaged()
        simulation.inputs.set_fault("AIN0", "STUCK", value=3.3)
        simulation.reset()
        stuck = averaged()
        simulation.inputs.clear_fault("AIN0")
        cleared = averaged()

    assert healthy > 1000
    assert shorted == 0
    assert stuck > healthy * 1.9
    assert cleared == healthy


def test_a_button_stuck_low_ignores_the_drive_and_keeps_it_for_later() -> None:
    with run_alone(BLINKY, virtual=True) as simulation:
        simulation.inputs.set_fault("BUTTON_MODE", "STUCK", value=0)
        with pytest.raises(looper.SimulationRefusedError, match="until the fault is cleared"):
            simulation.toggle_pin(simulation.pin("BUTTON_MODE").pin_id)
        assert simulation.pin("BUTTON_MODE").level == "low"

        simulation.inputs.set_fault("BUTTON_MODE", "STUCK", value=1)
        assert simulation.pin("BUTTON_MODE").level == "high"
        simulation.inputs.clear_fault("BUTTON_MODE")
        assert simulation.pin("BUTTON_MODE").level == "low", "the level before the fault"


def test_an_output_can_have_no_fault() -> None:
    with (
        run_alone(BLINKY, virtual=True) as simulation,
        pytest.raises(looper.SimulationRefusedError, match="LED_STATUS is an output"),
    ):
        simulation.inputs.set_fault("LED_STATUS", "STUCK", value=1)
