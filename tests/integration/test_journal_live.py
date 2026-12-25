"""The recorded events and the heap of looper's C++ blinky (looper-py#17).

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


FIRST_CALLS = ["adapter_blinky_millis", "adapter_blinky_gpio_set"]


def test_the_constructor_s_calls_are_the_first_of_every_boot(
    simulation: looper.Simulation,
) -> None:
    simulation.advance(0.7)
    reset_us = simulation.run_state().now_us
    simulation.reset()
    simulation.advance(0.01)

    first_boot, second_boot = simulation.calls(), simulation.calls(since_us=reset_us)

    assert [call.function for call in first_boot[:2]] == FIRST_CALLS
    assert [call.function for call in second_boot[:2]] == FIRST_CALLS
    assert (first_boot[0].sim_us, second_boot[0].sim_us) == (0, reset_us)


def test_the_calls_of_one_function_name_their_line(simulation: looper.Simulation) -> None:
    simulation.advance(1.2)

    # The very first calls come with an address the server cannot name yet.
    calls = simulation.calls("adapter_blinky_gpio_set", since_us=100_000)

    assert {call.function for call in calls} == {"adapter_blinky_gpio_set"}
    place = simulation.call_sites([calls[0].call_site])[calls[0].call_site]
    assert place.place_text.startswith("board_io.cpp:")


def test_the_heap_names_who_holds_its_blocks(simulation: looper.Simulation) -> None:
    simulation.advance(0.1)

    heap = simulation.memory().heap

    # The history reserved for its 32 values once and keeps the block.
    held = heap.site("blinky::History<double, 32>::push(double)")
    assert (held.blocks, held.bytes_used, held.origin) == (1, 32 * 8, "firmware")
    ours = {site.function for site in heap.outstanding if site.origin == "firmware"}
    assert ours == {held.function}
