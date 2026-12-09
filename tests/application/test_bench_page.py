"""The Bench page of a simulation and its changes (bench stage 2, L2-5), scripted."""

from __future__ import annotations

import pytest

from bench_doubles import OFF_BENCH, ON_BENCH
from doubles import ScriptedInspector
from looper import BenchMode, ProFeatureLockedError, Simulation, SimulationRefusedError


def on_a_bench() -> tuple[ScriptedInspector, Simulation]:
    inspector = ScriptedInspector()
    inspector.bench = ON_BENCH
    return inspector, Simulation(inspector)


def test_the_page_names_every_card_rail_and_wire() -> None:
    _, thermostat = on_a_bench()

    board = thermostat.bench_board()

    assert board.on_bench
    assert board.card("gateway").index == 1
    assert [tap.device for tap in board.rail("CAN1").taps] == ["thermostat", "gateway"]
    assert board.wires[0].delay_text == "+50 µs"
    with pytest.raises(KeyError):
        board.card("dashboard")


def test_off_a_bench_the_page_has_its_one_sentence() -> None:
    board = Simulation(ScriptedInspector()).bench_board()

    assert (board.on_bench, board.empty_text, board.cards) == (False, OFF_BENCH, ())


def test_a_delay_and_a_removal_are_asked_of_the_server() -> None:
    inspector, thermostat = on_a_bench()

    thermostat.change_bench(wire="HEAT_IGN", delay_us=80)
    thermostat.remove_from_bench("CONSOLE")

    assert inspector.bench_changes == [("HEAT_IGN", 80, False), ("CONSOLE", 0, True)]


def test_the_server_s_refusal_and_the_free_download_say_their_sentence() -> None:
    inspector, thermostat = on_a_bench()
    inspector.bench_refusal = "The bench lab has no join or wire called NOPE."
    with pytest.raises(SimulationRefusedError, match="no join or wire called NOPE"):
        thermostat.remove_from_bench("NOPE")
    inspector.bench_locked = True
    with pytest.raises(ProFeatureLockedError):
        thermostat.bench_board()


def test_the_bench_runs_loose_and_exact_again_as_asked() -> None:
    inspector, thermostat = on_a_bench()

    thermostat.change_bench(mode="loose", quantum_us=1000)
    thermostat.change_bench(mode=BenchMode.EXACT)

    assert inspector.bench_changes == [("loose", 1000, False), ("exact", 0, False)]
    with pytest.raises(ValueError, match="a wire and its delay_us, or a mode"):
        thermostat.change_bench(wire="HEAT_IGN", delay_us=80, mode="loose")
