"""A watch's format and the footprint through the gRPC adapter (looper-srv#10, #12)."""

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

RAM = contract.MemoryRegionView(
    name="RAM",
    origin=0x2000_0000,
    length=20_480,
    used=28,
    used_text="28 B of 20 kB",
    share_permille=1,
    budget_permille=1,
    state=contract.BUDGET_OVER,
    state_text="over the budget of 0.1 % by 8 B",
)


class TargetViewServicer(service.InspectorServicer):  # type: ignore[misc]
    """Writes channel 4 in hex, refuses every other channel, and answers one footprint."""

    def __init__(self) -> None:
        self.asked: list[Any] = []

    def FormatWatch(self, request: Any, context: Any) -> contract.WatchStarted:
        self.asked.append(request)
        if request.channel_id != 4:
            refused = contract.Ack(
                refusal=contract.REFUSAL_UNKNOWN_TARGET,
                refusal_text="There is no watch of that number.",
            )
            return contract.WatchStarted(ack=refused)
        watch = contract.WatchView(
            channel_id=4,
            path="output_latch",
            display_value="0x0F",
            format=request.format,
            formats=[contract.WATCH_FORMAT_NATURAL, contract.WATCH_FORMAT_HEX],
            format_note="hex shows the stored number, all 8 bits",
        )
        return contract.WatchStarted(watch=watch, ack=contract.Ack())

    def ObserveFootprint(self, request: Any, context: Any) -> contract.FootprintView:
        section = contract.SectionView(
            name=".bss", kind=contract.SECTION_BSS, region="RAM", size=12
        )
        symbol = contract.FootprintSymbol(
            name="counter", file="src/main.c", kind=contract.SECTION_BSS, size=4
        )
        file = contract.FootprintFile(
            path="src/main.c", display_path="src/main.c", flash_bytes=281, ram_bytes=22
        )
        return contract.FootprintView(
            available=True,
            regions=[RAM],
            sections=[section],
            files=[file],
            symbols=[symbol],
            summary_text="RAM 28 B",
        )


@pytest.fixture
def servicer() -> TargetViewServicer:
    return TargetViewServicer()


@pytest.fixture
def inspector(servicer: TargetViewServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_format_goes_out_by_its_number_and_comes_back_by_its_name(
    inspector: GrpcInspector, servicer: TargetViewServicer
) -> None:
    watch = inspector.format_watch(4, "hex")

    assert servicer.asked[0].format == contract.WATCH_FORMAT_HEX
    assert (watch.display_value, watch.format, watch.formats) == ("0x0F", "hex", ("natural", "hex"))
    assert watch.format_note == "hex shows the stored number, all 8 bits"


def test_a_refused_format_is_a_refusal_with_the_server_s_sentence(inspector: GrpcInspector) -> None:
    with pytest.raises(SimulationRefusedError, match="There is no watch of that number."):
        inspector.format_watch(7, "binary")


def test_a_format_that_is_none_of_the_five_is_refused_before_it_is_sent(
    inspector: GrpcInspector,
) -> None:
    with pytest.raises(ValueError, match="no number format 'octal'"):
        inspector.format_watch(4, "octal")  # type: ignore[arg-type]


def test_the_footprint_comes_with_its_regions_sections_files_and_symbols(
    inspector: GrpcInspector,
) -> None:
    footprint = inspector.read_footprint()

    (ram,) = footprint.regions
    assert (ram.state, ram.state_text, ram.is_within_budget) == (
        "over",
        "over the budget of 0.1 % by 8 B",
        False,
    )
    assert (footprint.sections[0].kind, footprint.symbols[0].kind) == ("bss", "bss")
    assert (footprint.files[0].display_path, footprint.files[0].ram_bytes) == ("src/main.c", 22)
