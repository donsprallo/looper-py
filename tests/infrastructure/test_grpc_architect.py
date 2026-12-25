"""The Architect's readings through the gRPC adapter, against a scripted server."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import (
    CodeContext,
    CodeFunction,
    CodeMeasure,
    FunctionUsage,
    MachineState,
    MachineTransition,
    ProFeatureLockedError,
    SharedAccess,
    SharedVariable,
    SimulationRefusedError,
    StackBound,
    StackFrame,
    StateMachine,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

READ = contract.IndexProgress(files_read=2, files_total=2, complete=True)


class ArchitectServicer(service.InspectorServicer):  # type: ignore[misc]
    """Answers the Architect's calls for a project of two files."""

    def __init__(self) -> None:
        self.stack_asked: list[str] = []
        self.followed: list[contract.MachineFollowRequest] = []
        self.follow_ack = contract.Ack()

    def ObserveModuleUsage(self, request: Any, context: Any) -> contract.ModuleUsageView:
        if request.module != "bsp":
            context.abort(grpc.StatusCode.FAILED_PRECONDITION, "No module, folder or layer ...")
        nvm = contract.ModuleUsageViewEntry(
            name="bsp/nvm", layer="bsp", state=contract.MODULE_USAGE_STATE_NEVER_RAN
        )
        led_set = contract.FunctionUsageView(
            name="led_set", path="bsp/led.c", line=12, counted=True, calls=7, calls_text="7 calls"
        )
        led = contract.ModuleUsageViewEntry(
            name="bsp/led",
            layer="bsp",
            state=contract.MODULE_USAGE_STATE_USED,
            public_functions=2,
            functions_run=1,
            calls=7,
            functions=[led_set],
        )
        return contract.ModuleUsageView(
            counting=True, progress=READ, used=True, modules=[nvm, led], since_us=10, at_us=50_000
        )

    def ObserveIsrContexts(self, request: Any, context: Any) -> contract.IsrContextView:
        task = contract.ExecutionContext(
            context_id="task/producer",
            kind=contract.CONTEXT_KIND_TASK,
            root_function="producer",
            origin_text="xTaskCreate app.c:68",
        )
        access = contract.SharedAccess(
            context_id="task/producer",
            function="count_once",
            kind_text="writes",
            place=contract.CodePlace(path="app.c", line=24),
        )
        shared = contract.SharedVariable(
            variable="count",
            is_volatile=True,
            context_ids=["task/producer", "main"],
            accesses=[access],
            finding_keys=["task-read-modify-write:app:count"],
            worst_tier=contract.TIER_CRITICAL,
        )
        return contract.IsrContextView(progress=READ, contexts=[task], shared=[shared])

    def ObserveStackWorstCase(self, request: Any, context: Any) -> contract.StackWorstCaseView:
        self.stack_asked.append(request.context_id)
        frame = contract.StackPathFrame(function="producer", path="app.c", line=27, bytes=128)
        entry = contract.StackEntry(
            context_id="task/producer",
            kind=contract.CONTEXT_KIND_TASK,
            worst_bytes=128,
            worst_text="128 B",
            bounded=True,
            worst_path=[frame],
        )
        return contract.StackWorstCaseView(entries=[entry], total_text="main 16 B")

    def ObserveFunctionMetrics(self, request: Any, context: Any) -> contract.FunctionMetricsView:
        nesting = contract.MeasureValue(key="nesting", value=5, tier=contract.TIER_NOTICEABLE)
        step = contract.FunctionMeasures(
            name="step", is_static=True, measures=[nesting], worst_tier=contract.TIER_NOTICEABLE
        )
        return contract.FunctionMetricsView(progress=READ, functions=[step])

    def ObserveStateMachines(self, request: Any, context: Any) -> contract.StateMachineList:
        context.abort(grpc.StatusCode.PERMISSION_DENIED, "The Architect is part of looper Pro")
        raise AssertionError("abort raises")

    def ObserveStateMachine(self, request: Any, context: Any) -> contract.FirmwareStateMachine:
        return contract.FirmwareStateMachine(
            machine_id=request.machine_id,
            name="C.mode",
            is_field=True,
            instance_choices=["one.mode"],
            states=[contract.MachineState(name="slow", value="0", is_initial=True, reached=True)],
            transitions=[
                contract.MachineTransition(source="*", target="slow", count=-1),
                contract.MachineTransition(source="slow", target="fast", count=0),
            ],
        )

    def FollowStateMachine(self, request: Any, context: Any) -> contract.Ack:
        self.followed.append(request)
        return self.follow_ack


@pytest.fixture
def servicer() -> ArchitectServicer:
    return ArchitectServicer()


@pytest.fixture
def inspector(servicer: ArchitectServicer) -> Iterator[GrpcInspector]:
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_the_contexts_and_what_they_share(inspector: GrpcInspector) -> None:
    read = inspector.read_code_contexts()

    assert read.is_complete
    assert read.contexts == (
        CodeContext(
            "task/producer",
            kind="task",
            root_function="producer",
            origin_text="xTaskCreate app.c:68",
        ),
    )
    assert read.shared == (
        SharedVariable(
            "count",
            is_volatile=True,
            context_ids=("task/producer", "main"),
            accesses=(SharedAccess("task/producer", "count_once", "writes", "app.c", 24),),
            finding_keys=("task-read-modify-write:app:count",),
            severity="critical",
        ),
    )


def test_a_stack_bound_with_its_path(servicer: ArchitectServicer, inspector: GrpcInspector) -> None:
    read = inspector.read_stack_bounds("task/producer")

    assert servicer.stack_asked == ["task/producer"]
    assert (read.is_complete, read.total_text) == (False, "main 16 B")
    assert read.of("task/producer") == StackBound(
        "task/producer",
        kind="task",
        is_bounded=True,
        worst_bytes=128,
        worst_text="128 B",
        worst_path=(StackFrame("producer", path="app.c", line=27, frame_bytes=128),),
    )


def test_a_function_with_its_measures(inspector: GrpcInspector) -> None:
    assert inspector.read_code_functions().functions == (
        CodeFunction(
            "step",
            is_static=True,
            severity="noticeable",
            measures=(CodeMeasure("nesting", 5.0, severity="noticeable"),),
        ),
    )


def test_a_machine_counts_no_transition_while_it_is_not_followed(
    inspector: GrpcInspector,
) -> None:
    assert inspector.read_machine("1") == StateMachine(
        "1",
        "C.mode",
        states=(MachineState("slow", "0", is_initial=True, is_reached=True),),
        transitions=(
            MachineTransition("*", "slow", count=None),
            MachineTransition("slow", "fast", count=0),
        ),
        is_field=True,
        instances=("one.mode",),
    )


def test_following_names_the_variable_and_a_refusal_is_one(
    servicer: ArchitectServicer, inspector: GrpcInspector
) -> None:
    inspector.follow_machine("1", "one.mode")
    servicer.follow_ack = contract.Ack(
        refusal=contract.REFUSAL_INVALID, refusal_text="no free channel"
    )

    with pytest.raises(SimulationRefusedError, match="no free channel"):
        inspector.follow_machine("1", "one.mode")
    first = servicer.followed[0]
    assert (first.machine_id, first.variable_path, first.follow) == ("1", "one.mode", True)


def test_the_modules_a_run_used(inspector: GrpcInspector) -> None:
    usage = inspector.read_module_usage("bsp")

    assert (usage.used, usage.is_counting, usage.is_complete) == (True, True, True)
    assert (usage.since_us, usage.at_us) == (10, 50_000)
    assert usage.unused == ("bsp/nvm",)
    led = usage.module("bsp/led")
    assert (led.layer, led.state, led.functions_run, led.calls) == ("bsp", "used", 1, 7)
    assert led.functions == (FunctionUsage("led_set", "bsp/led.c", 12, True, 7, "7 calls"),)
    with pytest.raises(KeyError, match="bsp/nvm, bsp/led"):
        usage.module("led")


def test_a_name_that_means_no_module_is_refused(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationRefusedError, match=r"^No module, folder or layer"):
        inspector.read_module_usage("bps")


def test_without_a_licence_the_refusal_is_its_own(inspector: GrpcInspector) -> None:
    with pytest.raises(ProFeatureLockedError, match="part of looper Pro"):
        inspector.read_machine_names()
