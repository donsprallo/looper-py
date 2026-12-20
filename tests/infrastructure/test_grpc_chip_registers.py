"""Simulated chips' registers through the gRPC adapter: map, values, history, poke (stage F)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import SimulationRefusedError
from looper.application.chip_register_port import HistoryWindow
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector


class ChipServicer(service.InspectorServicer):  # type: ignore[misc]
    """blinky's MCP23008, its latch written once by the firmware, and the pokes it takes."""

    def __init__(self) -> None:
        self.history_requests: list[Any] = []
        self.writes: list[Any] = []

    def DescribeRegisters(self, request: Any, context: Any) -> contract.RegisterMap:
        olat = contract.RegisterView(register_id=9, name="OLAT", address=0x0A, size_bits=8)
        expander = contract.PeripheralView(
            name="MCP23008",
            group_name="MCP23x08",
            base_address=0x20,
            registers=[olat],
            place_text="I2C1 0x20",
        )
        missing = contract.PeripheralView(name="U9 AS8510", unavailable_text="No SVD file.")
        return contract.RegisterMap(
            source_text="Simulation · 2 chips · 1 register",
            peripherals=[expander, missing],
            not_simulated_text="Not simulated: the firmware runs natively.",
        )

    def ReadRegisters(self, request: Any, context: Any) -> contract.RegisterValues:
        field = contract.FieldValue(
            name="GP0", value=1, value_text="1", chain_text="pin LED_MCP high"
        )
        value = contract.RegisterValue(
            register_id=9, raw=1, read=True, fields=[field], poked=True, poke_text="Written by you"
        )
        return contract.RegisterValues(values=[value])

    def ReadRegisterHistory(self, request: Any, context: Any) -> contract.RegisterHistory:
        self.history_requests.append(request)
        caused = [
            contract.CausedStep(sim_us=10, text="pin LED_MCP high", pin_id=4),
            contract.CausedStep(sim_us=3010, text="K3.7 closed", network="SW1", element="K3"),
        ]
        access = contract.RegisterAccessAt(
            sim_us=10,
            register_id=9,
            value=1,
            write=True,
            call_site=0x800,
            event_seq=77,
            text="MCP23008 OLAT ← 0x01",
            change_text="GP0 0 → 1",
            transfer_text="I2C1 0x20 W 0A 01",
            caused=caused,
        )
        return contract.RegisterHistory(
            accesses=[access], total=5, summary_text="newest first · MCP23008 OLAT · 1 of 5"
        )

    def WriteDeviceRegister(self, request: Any, context: Any) -> contract.Ack:
        self.writes.append(request)
        if request.value > 0xFF:
            return contract.Ack(refusal=contract.REFUSAL_INVALID, refusal_text="does not fit")
        return contract.Ack(command_seq=1)


@pytest.fixture
def servicer() -> ChipServicer:
    return ChipServicer()


@pytest.fixture
def inspector(servicer: ChipServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_chip_comes_with_its_place_and_one_without_a_description_says_why(
    inspector: GrpcInspector,
) -> None:
    described = inspector.describe_registers()

    expander, missing = described.peripherals
    assert described.not_simulated_text.startswith("Not simulated")
    assert (expander.place_text, missing.unavailable_text) == ("I2C1 0x20", "No SVD file.")


def test_a_value_says_it_was_poked_and_what_its_field_drives(inspector: GrpcInspector) -> None:
    (value,) = inspector.read_registers((9,), False)

    assert (value.poked, value.poke_text) == (True, "Written by you")
    assert value.field("GP0").chain_text == "pin LED_MCP high"


def test_the_history_window_is_sent_and_every_access_comes_with_what_it_caused(
    inspector: GrpcInspector, servicer: ChipServicer
) -> None:
    window = HistoryWindow(register_ids=(9,), from_us=5, to_us=50, writes_only=True, most=1)

    history = inspector.read_register_history(window)

    asked = servicer.history_requests[0]
    assert (list(asked.register_ids), asked.from_us, asked.to_us) == ([9], 5, 50)
    assert (asked.writes_only, asked.most) == (True, 1)
    (access,) = history.accesses
    assert (access.call_site, access.event_seq, access.change_text) == (0x800, 77, "GP0 0 → 1")
    pin, element = access.caused
    assert (pin.pin_id, element.pin_id, element.network, element.element) == (4, None, "SW1", "K3")
    assert (history.total, history.summary_text[:12]) == (5, "newest first")


def test_a_poke_and_its_undo_are_one_rpc_and_a_refusal_is_the_server_s(
    inspector: GrpcInspector, servicer: ChipServicer
) -> None:
    inspector.write_device_register(9, 0x40)
    inspector.undo_device_register(9)
    with pytest.raises(SimulationRefusedError, match="does not fit"):
        inspector.write_device_register(9, 0x100)

    poke, undo, _ = servicer.writes
    assert (poke.register_id, poke.value, poke.undo) == (9, 0x40, False)
    assert (undo.register_id, undo.undo) == (9, True)
