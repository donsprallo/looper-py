"""The KiCad bridge through the gRPC adapter, against a scripted server.

The Device page's parts and pin numbers from the schematic (K6, free) and the
schematic's findings (K5, Pro).
"""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import BoardEdgeKind, BoardNodeKind, DefinitionPlace, SchematicFinding
from looper.application.ports import ProFeatureLockedError
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

LOCKED = "The schematic check is part of looper Pro - no licence found."
CONVERTER = contract.BoardNode(
    key="device:SPI1:0",
    kind=contract.BoardNode.DEVICE,
    title="AS8510",
    part_ref="U3",
    part_text="U3 · AS8510",
)
LED = contract.BoardNode(
    key="pin:LED_STATUS", kind=contract.BoardNode.PIN, title="LED_STATUS", pin_number="57"
)
SENSOR = contract.BoardNode(
    key="part:schematic:U4",
    kind=contract.BoardNode.PART,
    title="U4",
    subtitle="TMP102xxDRL",
    part_origin=contract.PART_ORIGIN_SCHEMATIC,
    part_ref="U4",
    part_text="U4 · TMP102xxDRL",
)
NET = contract.BoardEdge(
    from_key="part:schematic:U4",
    to_key="bus:I2C1",
    kind=contract.BoardEdge.NET,
    text="I2C1_SDA",
    net_name="I2C1_SDA",
)
LINE = contract.SchematicFinding(
    key="S3:converter:CS",
    check="S3",
    text="converter: CS lies at PA4 in the schematic, looper.toml says PA3.",
    part_ref="U3",
    pin_name="PA3",
    net_name="AS8510_CS",
    node_key="device:converter",
    definition_place=contract.CodePlace(path="looper.toml", line=23),
)
HINT = contract.SchematicFinding(
    key="S10:U4", check="S10", text="U4 hangs on PB6/PB7.", part_ref="U4", is_hint=True
)


class SchematicServicer(service.InspectorServicer):  # type: ignore[misc]
    """Shows the schematic on the board; locks the findings until `licensed`."""

    def __init__(self) -> None:
        self.licensed = True
        self.hints: list[bool] = []

    def DescribeBoard(self, request: Any, context: Any) -> contract.BoardView:
        return contract.BoardView(
            nodes=[CONVERTER, LED, SENSOR], edges=[NET], schematic_text="blinky.kicad_sch · rev B"
        )

    def ObserveSchematicFindings(self, request: Any, context: Any) -> contract.SchematicFindingList:
        if not self.licensed:
            context.abort(grpc.StatusCode.PERMISSION_DENIED, LOCKED)
        self.hints.append(request.hints)
        findings = [LINE, HINT] if request.hints else [LINE]
        return contract.SchematicFindingList(
            header_text="blinky.kicad_sch · KiCad 9.0.0 · rev B · 19 parts, 26 nets",
            pins_source_text="Pins from the files",
            findings=findings,
            revision=3,
        )


@pytest.fixture
def servicer() -> SchematicServicer:
    return SchematicServicer()


@pytest.fixture
def inspector(servicer: SchematicServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_the_board_names_parts_and_pin_numbers_and_draws_an_ic_of_the_schematic(
    inspector: GrpcInspector,
) -> None:
    board = inspector.read_board()

    assert board.schematic_text == "blinky.kicad_sch · rev B"
    converter = board.node("device:SPI1:0")
    led = board.node("pin:LED_STATUS")
    assert converter is not None and led is not None
    assert (converter.part_ref, converter.part_text, led.pin_number) == ("U3", "U3 · AS8510", "57")
    [sensor] = board.parts
    assert (sensor.kind, sensor.part_origin, sensor.part_text) == (
        BoardNodeKind.PART,
        "schematic",
        "U4 · TMP102xxDRL",
    )
    [net] = board.edges
    assert (net.kind, net.net_name, net.to_key) == (BoardEdgeKind.NET, "I2C1_SDA", "bus:I2C1")


def test_the_findings_come_with_their_place_and_hints_only_when_asked(
    inspector: GrpcInspector, servicer: SchematicServicer
) -> None:
    plain = inspector.read_schematic_findings()
    with_hints = inspector.read_schematic_findings(hints=True)

    assert plain.findings == (
        SchematicFinding(
            key="S3:converter:CS",
            check="S3",
            text="converter: CS lies at PA4 in the schematic, looper.toml says PA3.",
            part_ref="U3",
            pin_name="PA3",
            net_name="AS8510_CS",
            node_key="device:converter",
            definition_place=DefinitionPlace("looper.toml", 23),
        ),
    )
    assert (plain.pins_source_text, plain.revision) == ("Pins from the files", 3)
    assert [finding.check for finding in with_hints.findings] == ["S3", "S10"]
    assert with_hints.defects == plain.findings
    assert servicer.hints == [False, True]


def test_without_the_licence_the_findings_are_locked(
    inspector: GrpcInspector, servicer: SchematicServicer
) -> None:
    servicer.licensed = False

    with pytest.raises(ProFeatureLockedError, match="The schematic check is part of looper Pro"):
        inspector.read_schematic_findings()
