"""Device page stage 2 through the gRPC adapter, against a scripted server.

The board from the files, images, places, unused components and parts.
"""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import BoardEdgeKind, BoardNodeKind, BoardSource, DefinitionPlace, UnusedComponent
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector

STORE = contract.BoardNode(
    key="device:store",
    kind=contract.BoardNode.DEVICE,
    title="store",
    images=["boot", "app"],
    definition_place=contract.CodePlace(path="looper.toml", line=16),
)
POT = contract.BoardNode(
    key="part:pot",
    kind=contract.BoardNode.PART,
    title="Pot",
    subtitle="Potentiometer · model",
    part_origin=contract.PART_ORIGIN_GRAPH,
    group_key="pot",
)
DRIVES = contract.BoardEdge(
    from_key="part:pot", to_key="channel:POT", kind=contract.BoardEdge.PART_DRIVES
)
SENSOR = contract.UnusedComponentView(
    component="sensor", text="sensor is used by no device.", toml_text="[[devices]]\n"
)


class FilesServicer(service.InspectorServicer):  # type: ignore[misc]
    """Describes a board from the files; marks store outside any image it is asked for."""

    def __init__(self) -> None:
        self.asked: list[str] = []

    def DescribeBoard(self, request: Any, context: Any) -> contract.BoardView:
        self.asked.append(request.image)
        store = contract.BoardNode()
        store.CopyFrom(STORE)
        if request.image:
            store.outside_image = True
            store.outside_image_text = f"not in image {request.image}"
        return contract.BoardView(
            nodes=[store, POT],
            edges=[DRIVES],
            source=contract.BOARD_SOURCE_FILES,
            source_text="From the files.",
            images=["boot", "app"],
            unused_components=[SENSOR],
        )


@pytest.fixture
def servicer() -> FilesServicer:
    return FilesServicer()


@pytest.fixture
def inspector(servicer: FilesServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_board_from_the_files_says_so_with_its_images_and_unused_components(
    inspector: GrpcInspector,
) -> None:
    board = inspector.read_board()

    assert (board.source, board.source_text) == (BoardSource.FILES, "From the files.")
    assert board.images == ("boot", "app")
    assert board.unused_components == (
        UnusedComponent("sensor", "sensor is used by no device.", "[[devices]]\n"),
    )
    store = board.node("device:store")
    assert store is not None
    assert (store.images, store.definition_place) == (
        ("boot", "app"),
        DefinitionPlace("looper.toml", 16),
    )


def test_an_image_is_asked_for_and_what_it_leaves_out_is_marked(
    inspector: GrpcInspector, servicer: FilesServicer
) -> None:
    board = inspector.read_board("boot")

    store = board.node("device:store")
    assert store is not None
    assert (store.outside_image, store.outside_image_text) == (True, "not in image boot")
    assert servicer.asked == ["boot"]


def test_a_part_of_the_graph_is_a_part_with_its_group_and_its_wire(
    inspector: GrpcInspector,
) -> None:
    board = inspector.read_board()

    [pot] = board.parts
    assert (pot.kind, pot.part_origin, pot.group_key) == (BoardNodeKind.PART, "graph", "pot")
    assert board.edges[0].kind == BoardEdgeKind.PART_DRIVES
    assert board.node("part:pot") == pot
    assert pot.definition_place is None
