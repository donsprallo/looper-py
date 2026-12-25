"""Which modules of blinky a run used, on its counting build (looper-srv#54).

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them, and with a looper-srv that does not serve the call. The
Architect is Pro: the development switch unlocks it in a debug build.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterator

import pytest

import looper
from server_under_test import FIXTURES, run_alone

DEFINITION = FIXTURES / "blinky" / "looper.toml"


@pytest.fixture(scope="module")
def counting() -> Iterator[looper.Simulation]:
    """Blinky's counting build, 50 ms into its run."""
    yield from _blinky(counting=True)


@pytest.fixture
def plain() -> Iterator[looper.Simulation]:
    """Blinky as looper.toml builds it."""
    yield from _blinky(counting=False)


def _blinky(*, counting: bool) -> Iterator[looper.Simulation]:
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with pytest.MonkeyPatch.context() as environment:
        environment.setenv("LOOPER_DEV_EDITION", "pro")
        with run_alone(DEFINITION, virtual=True, counting=counting) as started:
            started.advance(0.05)
            _skip_without_the_call(started)
            yield started


def _skip_without_the_call(simulation: looper.Simulation) -> None:
    try:
        simulation.architect.module_usage(wait_seconds=0.0)
    except looper.SimulationUnreachableError as unserved:
        pytest.skip(f"this looper-srv does not say which modules ran: {unserved}")


# The plain build goes first: a fixture runs one simulation at a time.
def test_a_build_that_does_not_count_fails_with_how_to_get_one(plain: looper.Simulation) -> None:
    with pytest.raises(AssertionError, match=r"expected app to be used: .*--counting"):
        plain.expect_used("app")


def test_the_application_was_used(counting: looper.Simulation) -> None:
    usage = counting.expect_used("app")

    assert usage.is_complete
    assert usage.modules[0].state == looper.ModuleState.USED
    assert usage.modules[0].functions[0].calls > 0


def test_every_module_says_whether_it_ran(counting: looper.Simulation) -> None:
    usage = counting.architect.module_usage()

    assert usage.used
    assert set(usage.unused) == {
        one.name
        for one in usage.modules
        if one.functions_run == 0
        and one.public_functions
        and one.state != looper.ModuleState.NOT_COUNTED
    }


def test_a_misspelt_module_is_refused(counting: looper.Simulation) -> None:
    with pytest.raises(looper.SimulationRefusedError, match="No module, folder or layer"):
        counting.expect_used("led_drive")
