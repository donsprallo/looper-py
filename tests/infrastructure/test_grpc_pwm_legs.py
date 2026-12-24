"""PWM legs through the gRPC adapter, against a scripted server: read, streamed, fed to a model."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import PwmLeg, SignalGraph
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

PHASE_U = contract.PwmView(
    pwm_id=1,
    name="U",
    pin="BOARD_PIN_UH",
    complementary=True,
    complementary_pin="BOARD_PIN_UL",
    deadtime_ns=500,
    leg=contract.PWM_LEG_STATE_CHOP_HIGH,
    leg_text="chopping, high switch only",
    since_ns=12_345_678,
)
FAN = contract.PwmView(pwm_id=2, name="FAN", enabled=True, duty=0.5)
GATES_TEXT = "leg_a follows each switch of a PWM leg: the step is split at every edge."


class LegServicer(service.InspectorServicer):  # type: ignore[misc]
    """One leg and one ordinary output, and a model with a gate input."""

    def __init__(self) -> None:
        self.graph: contract.SignalGraphRequest | None = None

    def Describe(self, request: Any, context: Any) -> contract.Description:
        return contract.Description(
            capabilities=[contract.CAPABILITY_PWM, contract.CAPABILITY_PWM_LEGS]
        )

    def ObservePwms(self, request: Any, context: Any) -> contract.PwmList:
        return contract.PwmList(pwms=[PHASE_U, FAN])

    def MeasurePwm(self, request: Any, context: Any) -> contract.PwmMeasurement:
        return contract.PwmMeasurement(
            pwm_id=1, measured=True, high_width_ns=19_500.0, leg_text="chopping, both switches"
        )

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        states = list(contract.PwmLegState.values())
        return contract.EventBatch(
            events=[
                contract.Event(sim_us=10, pwm=contract.PwmChange(pwm_id=1, leg=leg, since_ns=9_750))
                for leg in states
            ]
        )

    def ListModels(self, request: Any, context: Any) -> contract.ModelList:
        drive = contract.ModelView(
            name="BldcDrive", inputs=["leg_a", "load"], gate_inputs=["leg_a"], gates_text=GATES_TEXT
        )
        return contract.ModelList(models=[drive])

    def ApplySignalGraph(self, request: Any, context: Any) -> contract.Ack:
        self.graph = request
        return contract.Ack()


@pytest.fixture
def servicer() -> LegServicer:
    return LegServicer()


@pytest.fixture
def inspector(servicer: LegServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_leg_comes_with_its_two_pins_its_dead_time_and_its_state(
    inspector: GrpcInspector,
) -> None:
    phase = inspector.read_pwms().outputs[0]

    assert (phase.complementary, phase.pin, phase.complementary_pin) == (
        True,
        "BOARD_PIN_UH",
        "BOARD_PIN_UL",
    )
    assert (phase.deadtime_ns, phase.leg, phase.since_ns) == (500, PwmLeg.CHOP_HIGH, 12_345_678)
    assert phase.leg_text == "chopping, high switch only"


def test_an_ordinary_output_has_no_leg(inspector: GrpcInspector) -> None:
    fan = inspector.read_pwms().outputs[1]

    assert (fan.complementary, fan.leg, fan.leg_text, fan.deadtime_ns) == (False, None, "", 0)


def test_every_state_of_the_contract_arrives_with_its_nanosecond(inspector: GrpcInspector) -> None:
    changes = inspector.read_events(epoch=1, from_event_seq=0).pwm_changes

    assert [change.leg for change in changes] == [None, *PwmLeg]
    assert {change.since_ns for change in changes} == {9_750}


def test_a_measurement_says_which_state_the_leg_held(inspector: GrpcInspector) -> None:
    measured = inspector.measure_pwm(1, 0, 1_000)

    assert (measured.high_width_ns, measured.leg_text) == (19_500.0, "chopping, both switches")


def test_the_capability_is_named_as_the_window_asks_for_it(inspector: GrpcInspector) -> None:
    assert inspector.describe().capabilities == ("pwm", "pwm_legs")


def test_a_leg_feeds_a_model_s_gate_input(inspector: GrpcInspector, servicer: LegServicer) -> None:
    (drive,) = inspector.list_models()
    assert (drive.gate_inputs, drive.gates_text) == (("leg_a",), GATES_TEXT)

    inspector.apply_signal_graph(
        SignalGraph()
        .pwm_leg("u", 1, group="motor")
        .value("load", 0.02)
        .model("drive", drive.name, inputs=["u", "load"])
    )

    assert servicer.graph is not None
    leg, _, model = servicer.graph.nodes
    assert (leg.key, leg.kind, leg.source, leg.group_key) == ("u", "pwm", 1, "motor")
    assert [read.node for read in model.inputs] == ["u", "load"]
