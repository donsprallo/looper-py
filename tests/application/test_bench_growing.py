"""A bench that grows from the window, and a join with a device on a bench (L2-4)."""

from __future__ import annotations

from dataclasses import replace

from bench_doubles import GATEWAY, ON_BENCH
from doubles import ScriptedInspector
from looper import Bench, BenchDevice, BenchPhase, BenchState, Bus, Simulation
from looper.application.ports import SimulationUnreachableError

CAN1 = Bus(bus_id=1, kind="can", name="CAN1", accepts_messages=True)
THERMOSTAT = BenchDevice("thermostat", leader=True, this_device=True, address="127.0.0.1:1")
GATEWAY_DEVICE = BenchDevice("gateway", index=1, address="127.0.0.1:2")
DASHBOARD = BenchDevice("dashboard", index=2, address="127.0.0.1:3")
#: The gateway on the bench lab, which the thermostat leads.
ON_LAB = replace(
    GATEWAY,
    bench_name="lab",
    joining_text="dashboard joins the bench lab (thermostat, gateway) as a third device.",
)


class Attacher:
    """Attaches to a server at an address, and remembers which ones it attached to."""

    def __init__(self) -> None:
        self.addresses: list[str] = []
        self.inspectors: dict[str, ScriptedInspector] = {}

    def __call__(self, address: str) -> Simulation:
        self.addresses.append(address)
        self.inspectors[address] = ScriptedInspector()
        return Simulation(self.inspectors[address])


class Restarting(ScriptedInspector):
    """A leader whose server is down for the bench's restart."""

    def read_bench(self) -> BenchState:
        raise SimulationUnreachableError("the bench restarts")


def a_bench(leader: ScriptedInspector) -> tuple[Bench, ScriptedInspector, Attacher]:
    """The thermostat leading the gateway, as `run_bench` started them."""
    gateway = ScriptedInspector()
    attach = Attacher()
    members = {"thermostat": Simulation(leader), "gateway": Simulation(gateway)}
    return Bench(members, "thermostat", attach=attach), gateway, attach


def bench_of(*devices: BenchDevice) -> BenchState:
    return replace(ON_BENCH, devices=devices)


def test_a_device_that_joined_is_a_member_through_its_own_server() -> None:
    leader = ScriptedInspector()
    bench, _, attach = a_bench(leader)
    leader.bench = bench_of(THERMOSTAT, GATEWAY_DEVICE, DASHBOARD)

    assert bench.member_names == ("thermostat", "gateway", "dashboard")
    assert bench.member("dashboard") is bench.members["dashboard"]
    assert attach.addresses == ["127.0.0.1:3"]


def test_a_member_that_left_is_let_go() -> None:
    leader = ScriptedInspector()
    bench, gateway, _ = a_bench(leader)
    leader.bench = bench_of(THERMOSTAT)

    assert bench.member_names == ("thermostat",)
    assert gateway.closed


def test_a_member_whose_server_moved_is_attached_to_again() -> None:
    leader = ScriptedInspector()
    bench, gateway, attach = a_bench(leader)
    leader.bench = bench_of(THERMOSTAT, GATEWAY_DEVICE)
    assert bench.member_names == ("thermostat", "gateway")

    leader.bench = bench_of(THERMOSTAT, replace(GATEWAY_DEVICE, address="127.0.0.1:9"))
    moved = bench.member("gateway")

    assert gateway.closed
    assert attach.addresses == ["127.0.0.1:9"]
    assert moved is not None


def test_while_the_bench_restarts_the_members_stay_those_seen_last() -> None:
    bench, _, attach = a_bench(Restarting())

    assert bench.member_names == ("thermostat", "gateway")
    assert attach.addresses == []


def test_a_bench_under_way_keeps_its_members() -> None:
    leader = ScriptedInspector()
    bench, _, _ = a_bench(leader)
    leader.bench = replace(bench_of(THERMOSTAT), phase=BenchPhase.JOINING)

    assert bench.member_names == ("thermostat", "gateway")


def test_a_bench_without_an_attacher_keeps_to_the_members_it_was_given() -> None:
    leader = ScriptedInspector()
    members = {"thermostat": Simulation(leader), "gateway": Simulation(ScriptedInspector())}
    bench = Bench(members, "thermostat")
    leader.bench = bench_of(THERMOSTAT, GATEWAY_DEVICE, DASHBOARD)

    assert bench.member_names == ("thermostat", "gateway")


def test_closing_lets_go_of_a_member_that_joined_later() -> None:
    leader = ScriptedInspector()
    bench, _, attach = a_bench(leader)
    leader.bench = bench_of(THERMOSTAT, GATEWAY_DEVICE, DASHBOARD)
    bench.member("dashboard")

    bench.close()

    assert attach.inspectors["127.0.0.1:3"].closed


def test_a_candidate_on_a_bench_is_joined_and_the_server_decides() -> None:
    inspector = ScriptedInspector()
    inspector.buses = (CAN1,)
    dashboard = Simulation(inspector)
    not_by_this_client = replace(ON_LAB, joinable=False, reason_text="the server's to say")

    state = dashboard.join_bus("CAN1", peer=not_by_this_client, peer_bus="CAN1")

    assert inspector.joins == [(1, "gw-1", 5)]
    assert state.phase is BenchPhase.ON_BENCH
