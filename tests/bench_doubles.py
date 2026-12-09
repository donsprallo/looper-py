"""The bench part of the scripted inspector: a bench that forms after a few looks, or a refusal."""

from __future__ import annotations

from dataclasses import replace

from looper.application.ports import ProFeatureLockedError, SimulationRefusedError
from looper.domain.model.bench import (
    BenchDevice,
    BenchMode,
    BenchPhase,
    BenchState,
    JoinBusChoice,
    JoinCandidate,
    JoinCandidates,
    JoinKind,
    JoinPorts,
)
from looper.domain.model.bench_board import BenchBoard, BenchCard, BenchRail, BenchTap
from looper.domain.model.bench_wires import BenchPinWire, JoinPinChoice

FREE = "Bench is part of looper Pro - this is the free download."

#: The thermostat leading, the gateway on CAN1 with it.
ON_BENCH = BenchState(
    revision=3,
    phase=BenchPhase.ON_BENCH,
    name="lab",
    title="BENCH · one clock · thermostat leads",
    devices=(
        BenchDevice("thermostat", state_text="halted", leader=True, this_device=True),
        BenchDevice("gateway", state_text="halted", index=1),
    ),
)
ALONE = BenchState(revision=1)
GATEWAY = JoinCandidate(
    instance_id="gw-1",
    firmware_name="gateway",
    joinable=True,
    buses=(JoinBusChoice(7, "CAN2"), JoinBusChoice(5, "CAN1", preselected=True)),
)
#: The gateway as a wire from an output sees it: IGN fits, its own output does not.
GATEWAY_PINS = replace(
    GATEWAY,
    buses=(),
    pins=(
        JoinPinChoice(3, "LED", reason_text="an output: a wire ends at an input"),
        JoinPinChoice(8, "IGN", is_input=True, preselected=True),
        JoinPinChoice(9, "WAKE", is_input=True),
    ),
)
#: The Bench page of ON_BENCH: two cards, CAN1, the wire HEAT_IGN.
BOARD = BenchBoard(
    revision=4,
    title="BENCH · 2 devices · one clock · thermostat leads",
    cards=(BenchCard("thermostat", leader=True, this_device=True), BenchCard("gateway", index=1)),
    rails=(
        BenchRail(
            "CAN1", taps=(BenchTap("thermostat", "bus:CAN1"), BenchTap("gateway", "bus:CAN1"))
        ),
    ),
    wires=(BenchPinWire("HEAT_IGN", delay_us=50, delay_text="+50 µs"),),
)
OFF_BENCH = "This device is on no bench. Join a bus from the Device page to start one."
SLOW_WIRE = "The bench steps every 9 µs while this wire is on: about 111× slower than without it."


class ScriptedBench:
    """Answers the bench questions; a join or leave is under way for `looks_until_done` looks."""

    def __init__(self) -> None:
        self.bench = ALONE
        self.bench_refusal = ""
        self.bench_locked = False
        self.looks_until_done = 2
        self.bench_failure = ""
        self.joins: list[tuple[int, str, int]] = []
        self.asked_ports: list[JoinPorts] = []
        self.bench_changes: list[tuple[str, int, bool]] = []
        self._target: BenchState | None = None

    def read_bench(self) -> BenchState:
        self._refuse_bench_if_asked()
        if self._target is not None:
            self.looks_until_done -= 1
            if self.looks_until_done <= 0:
                self.bench, self._target = self._target, None
        return self.bench

    def read_join_candidates(self, bus_id: int, ports: JoinPorts) -> JoinCandidates:
        self._refuse_bench_if_asked()
        self.asked_ports.append(ports)
        if ports.kind is JoinKind.PIN:
            return JoinCandidates("Wire a pin", (GATEWAY_PINS,), _speed_text(ports.delay_us))
        return JoinCandidates(title=f"Join bus {bus_id}", candidates=(GATEWAY,))

    def join_bus(
        self, bus_id: int, peer_instance_id: str, peer_bus_id: int, ports: JoinPorts
    ) -> BenchState:
        self._refuse_bench_if_asked()
        self.joins.append((bus_id, peer_instance_id, peer_bus_id))
        self.asked_ports.append(ports)
        return self._under_way(BenchPhase.JOINING, ON_BENCH)

    def leave_bench(self) -> BenchState:
        self._refuse_bench_if_asked()
        return self._under_way(BenchPhase.LEAVING, replace(ALONE, revision=9))

    def read_bench_board(self) -> BenchBoard:
        self._refuse_bench_if_asked()
        if self.bench.phase is not BenchPhase.ON_BENCH:
            return BenchBoard(revision=1, empty_text=OFF_BENCH)
        return BOARD

    def change_bench_mode(self, mode: BenchMode, quantum_us: int = 0) -> BenchState:
        self._refuse_bench_if_asked()
        self.bench_changes.append((mode.value, quantum_us, False))
        return self.bench

    def change_bench(self, join: str, *, delay_us: int = 0, remove: bool = False) -> BenchState:
        self._refuse_bench_if_asked()
        self.bench_changes.append((join, delay_us, remove))
        return self.bench

    def _under_way(self, phase: BenchPhase, done: BenchState) -> BenchState:
        """The answer at once; `done` after the looks, or back alone with the failure."""
        self.bench = replace(self.bench, phase=phase)
        self._target = done
        if self.bench_failure:
            self._target = replace(ALONE, revision=5, failed_text=self.bench_failure)
        return self.bench

    def _refuse_bench_if_asked(self) -> None:
        if self.bench_locked:
            raise ProFeatureLockedError(FREE)
        if self.bench_refusal:
            raise SimulationRefusedError(self.bench_refusal)


def _speed_text(delay_us: int) -> str:
    """The server's price of a short wire; empty from 20 µs on."""
    return SLOW_WIRE if delay_us < 20 else ""
