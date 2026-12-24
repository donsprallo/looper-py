"""The recorded events of looper's C++ blinky, read by kind (looper-py#17).

The LED toggles every 500 ms, and the constructor of the global LED object
calls the hardware layer before ``main``.

Needs a looper-docs checkout beside this one and a C++ compiler, and skips
without them.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator

import pytest

import looper
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "blinky_cpp" / "looper.toml"


@pytest.fixture
def simulation() -> Iterator[looper.Simulation]:
    """blinky_cpp on a halted clock."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("g++") is None and shutil.which("clang++") is None:
        pytest.skip("no C++ compiler on PATH")
    with run_alone(DEFINITION, virtual=True) as started:
        yield started


def test_the_led_s_edges_are_half_a_second_apart(simulation: looper.Simulation) -> None:
    simulation.advance(3.0)

    edges = simulation.pin_edges("LED_STATUS", since_us=100_000)

    times = [edge.sim_us for edge in edges]
    assert len(times) >= 5
    pauses = {later - earlier for earlier, later in zip(times, times[1:], strict=False)}
    assert {round(pause / 1000) for pause in pauses} == {500}
    assert all(edge.by_firmware for edge in edges)
    assert [edge.high for edge in edges[:2]] in ([True, False], [False, True])
