"""A simulation's displays through the gRPC adapter (looper-srv#94)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import SimulationRefusedError
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector


class DisplayServicer(service.InspectorServicer):  # type: ignore[misc]
    """One 4 x 2 display, inverted, and a refusal for any other name."""

    def ObserveDisplays(self, request: Any, context: Any) -> contract.DisplayList:
        entry = contract.DisplayEntry(
            name="oled",
            model="SSD1306",
            width=4,
            height=2,
            depth=1,
            target_text="SSD1306 · 4 × 2 · I2C1 0x3C",
        )
        return contract.DisplayList(displays=[entry])

    def ReadDisplay(self, request: Any, context: Any) -> contract.DisplayFrame:
        if request.name != "oled":
            context.abort(
                grpc.StatusCode.NOT_FOUND, "No display is called 'tft'. The displays are: oled."
            )
        return contract.DisplayFrame(
            name="oled",
            sim_us=60_000,
            width=4,
            height=2,
            depth=1,
            pixels=bytes([0, 0, 1, 1, 1, 1, 0, 0]),
            display_on=True,
            contrast=0x40,
            inverted=True,
            frames_written=2,
            rows_per_byte=8,
        )


@pytest.fixture
def inspector() -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(DisplayServicer(), server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_the_list_and_a_frame_arrive_with_every_fact(inspector: GrpcInspector) -> None:
    (entry,) = inspector.observe_displays()
    frame = inspector.read_display("oled")

    assert (entry.width, entry.height, entry.unavailable_text) == (4, 2, "")
    assert frame.text() == "..##\n##.."
    assert (frame.inverted, frame.display_on, frame.contrast) == (True, True, 0x40)
    assert (frame.frames_written, frame.rows_per_byte, frame.sim_us) == (2, 8, 60_000)


def test_an_unknown_display_is_refused_in_the_server_s_words(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="The displays are: oled"):
        inspector.read_display("tft")
