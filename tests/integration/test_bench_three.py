"""A third device joins a running bench from its window, run in looper-srv (bench stage 2, L2-4).

``looper.run_bench`` starts the thermostat and the gateway of looper-docs on
one bench; the dashboard (``fixtures/dashboard``, a CAN1 listener) runs
alone. Its Join dialog lists the thermostat as a candidate on that bench, and
joining it adds the dashboard: the bench restarts at 0 s with its next
generation, the thermostat still leading, and the `Bench` of the test grows
to three members. Then the dashboard counts the thermostat's status frames.

Needs a looper-docs checkout beside this one with the thermostat, gateway
and dashboard fixtures, a C compiler, and a debug build of looper-srv that
runs benches; skips without them. Each fixture is locked as srv's
conformance suite locks it; the servers use a registry of their own.
"""

from __future__ import annotations

import os
import shutil
import time
from collections.abc import Callable, Iterator
from contextlib import ExitStack
from pathlib import Path

import pytest

import looper
from fixture_lock import simulation_of
from server_under_test import FIXTURES, SRV_EXE, server_command

THERMOSTAT = FIXTURES / "thermostat" / "looper.toml"
GATEWAY = FIXTURES / "gateway" / "looper.toml"
DASHBOARD = FIXTURES / "dashboard" / "looper.toml"
#: This run's own bench name: the host's pipes and the bench's room are named after it.
BENCH_NAME = f"py-three-{os.getpid()}"
#: How long a join may take: the devices are built as libraries first.
JOIN_SECONDS = 900.0
#: How long a server takes at most to say what changed: it looks five times a second.
LOOK_SECONDS = 30.0


def _skip_without_what_a_bench_needs() -> None:
    if not all(path.is_file() for path in (THERMOSTAT, GATEWAY, DASHBOARD)):
        pytest.skip(f"no thermostat, gateway and dashboard fixtures in {FIXTURES}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    if not SRV_EXE.is_file():
        pytest.skip(f"no looper-srv at {SRV_EXE}")


def _pair_toml(folder: Path) -> Path:
    """A bench file of the thermostat leading the gateway, joined on CAN1."""
    path = folder / "bench.toml"
    path.write_text(
        f'[bench]\nname = "{BENCH_NAME}"\n\n'
        f'[[members]]\nname = "thermostat"\nproject = "{THERMOSTAT.resolve().as_posix()}"\n\n'
        f'[[members]]\nname = "gateway"\nproject = "{GATEWAY.resolve().as_posix()}"\n\n'
        '[[joins]]\nbus = "CAN1"\nmembers = { thermostat = "CAN1", gateway = "CAN1" }\n',
        encoding="utf-8",
    )
    return path


def _eventually[Seen](
    look: Callable[[], Seen], done: Callable[[Seen], bool], seconds: float
) -> Seen:
    """What `look` sees once `done` says so, or what it saw last when time ran out."""
    deadline = time.monotonic() + seconds
    seen = look()
    while not done(seen) and time.monotonic() < deadline:
        time.sleep(0.25)
        seen = look()
    return seen


def _candidate_on_bench(dashboard: looper.Simulation) -> looper.JoinCandidate:
    """The thermostat in the dashboard's Join dialog, once its row names its bench."""
    return _eventually(
        lambda: dashboard.join_candidates("CAN1").running("thermostat"),
        lambda row: bool(row.bench_name),
        LOOK_SECONDS,
    )


def _watched(simulation: looper.Simulation, name: str) -> Callable[[], int]:
    """A look at a variable of the firmware, through a watch set now."""
    variable = next(one for one in simulation.variables() if one.name == name)
    channel_id = simulation.watch_variable(variable.variable_id).channel_id

    def look() -> int:
        watches = simulation.watches()
        return int(next(one for one in watches if one.channel_id == channel_id).value)

    return look


@pytest.fixture(scope="module")
def started(
    tmp_path_factory: pytest.TempPathFactory,
) -> Iterator[tuple[looper.Bench, looper.Simulation]]:
    """The pair on one bench and the dashboard alone, halted, with a registry of their own."""
    _skip_without_what_a_bench_needs()
    folder = tmp_path_factory.mktemp("bench-three")
    with ExitStack() as stack, pytest.MonkeyPatch.context() as environment:
        for project in (THERMOSTAT, GATEWAY, DASHBOARD):
            stack.enter_context(simulation_of(project))
        environment.setenv("LOOPER_DEV_EDITION", "pro")
        environment.setenv("LOOPER_SERVERS_DIR", str(folder / "servers"))
        bench = stack.enter_context(looper.run_bench(_pair_toml(folder), server=server_command()))
        dashboard = stack.enter_context(
            looper.run(DASHBOARD, virtual=True, server=server_command())
        )
        yield bench, dashboard


def test_the_dashboard_joins_the_bench_of_two_and_the_bench_grows(
    started: tuple[looper.Bench, looper.Simulation],
) -> None:
    bench, dashboard = started
    row = _candidate_on_bench(dashboard)

    joined = dashboard.join_bus("CAN1", peer=row, peer_bus="CAN1", timeout_s=JOIN_SECONDS)
    names = _eventually(lambda: bench.member_names, lambda seen: len(seen) == 3, JOIN_SECONDS)

    assert row.bench_name == BENCH_NAME
    assert "joins the bench" in row.joining_text, row.joining_text
    assert joined.phase is looper.BenchPhase.ON_BENCH
    assert set(joined.device_names) == {"thermostat", "gateway", "dashboard"}
    assert joined.leader is not None
    assert joined.leader.name == "thermostat"
    assert names[0] == "thermostat"
    assert set(names) == {"thermostat", "gateway", "dashboard"}
    assert bench.leader.wait_for_bench().title.startswith("BENCH · 3 devices")


def test_the_dashboard_on_the_bench_hears_the_thermostat(
    started: tuple[looper.Bench, looper.Simulation],
) -> None:
    bench, dashboard = started
    if len(bench.member_names) < 3:
        pytest.skip("the dashboard did not join the bench")
    for name in bench.member_names:
        bench.member(name).wait_for_bench()

    status_frames = _watched(dashboard, "status_frames")
    bench.advance(0.25)
    counted = _eventually(status_frames, lambda frames: frames > 0, LOOK_SECONDS)

    assert counted > 0, "the dashboard counts the thermostat's status frames"
    assert bench.member("dashboard").bench_state().this_device is not None
