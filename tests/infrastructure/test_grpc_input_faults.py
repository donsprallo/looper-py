"""Faults at the inputs through the gRPC adapter: the request and the server's refusal."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import InputFaultKind, SimulationRefusedError
from looper.domain.model.input_faults import InputFault
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector


class InputFaultServicer(service.InspectorServicer):  # type: ignore[misc]
    """Takes every fault but one at pin 99."""

    def __init__(self) -> None:
        self.requests: list[Any] = []

    def SetInputFault(self, request: Any, context: Any) -> contract.Ack:
        self.requests.append(request)
        if request.pin_id == 99:
            return contract.Ack(
                refusal=contract.REFUSAL_UNKNOWN_TARGET,
                refusal_text="that pin is not one the simulation has",
            )
        return contract.Ack(command_seq=1)


@pytest.fixture
def servicer() -> InputFaultServicer:
    return InputFaultServicer()


@pytest.fixture
def inspector(servicer: InputFaultServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_input_0_and_value_0_are_named_and_a_value_nobody_gave_is_not(
    inspector: GrpcInspector, servicer: InputFaultServicer
) -> None:
    inspector.set_input_fault(InputFault(InputFaultKind.STUCK, pin_id=0, value=0.0))
    inspector.set_input_fault(
        InputFault(InputFaultKind.SHORT_TO_GROUND, channel_id=0, until_restart=True)
    )

    low, short = servicer.requests
    assert (low.WhichOneof("input"), low.kind) == ("pin_id", contract.INPUT_FAULT_STUCK)
    assert low.HasField("value") and low.value == 0.0 and not low.until_restart
    assert (short.WhichOneof("input"), short.kind) == (
        "channel_id",
        contract.INPUT_FAULT_SHORT_TO_GROUND,
    )
    assert not short.HasField("value") and short.until_restart


def test_a_fault_the_server_declines_is_refused_in_its_words(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="that pin is not one"):
        inspector.set_input_fault(InputFault(InputFaultKind.NONE, pin_id=99))
