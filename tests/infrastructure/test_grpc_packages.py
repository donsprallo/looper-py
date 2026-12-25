"""The project's packages through the gRPC adapter, and what else names a package."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import Package, Packages, SimulationUnreachableError
from looper.infrastructure.board_translation import node_of
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector
from looper.infrastructure.grpc_packages import packages_of
from looper.infrastructure.time_model_translation import restart_step_of

COMMIT = "4f1c2e9" + "0" * 33


class PackageServicer(service.InspectorServicer):  # type: ignore[misc]
    """A project whose one package was changed in the cache."""

    def ListPackages(self, request: Any, context: Any) -> contract.PackageList:
        chips = contract.PackageView(
            name="looper-chips",
            version_text="0.3.0",
            commit=COMMIT,
            origin_text="cache of this computer",
            place_text="github.com/donsprallo/looper-chips",
            direct=True,
            problem_text="does not hold what looper.lock says",
        )
        return contract.PackageList(
            state=contract.PACKAGES_STATE_CHANGED,
            problem_text="looper-chips does not hold what looper.lock says",
            command="looper-srv deps fetch",
            packages=[chips],
        )

    def ListModels(self, request: Any, context: Any) -> contract.ModelList:
        model = contract.ModelView(name="Ntc", origin="package", package="looper-chips")
        return contract.ModelList(models=[model])


def _served(servicer: service.InspectorServicer) -> Iterator[GrpcInspector]:
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    inspector = GrpcInspector(f"127.0.0.1:{port}")
    yield inspector
    inspector.close()
    server.stop(None)


@pytest.fixture
def inspector() -> Iterator[GrpcInspector]:
    yield from _served(PackageServicer())


@pytest.fixture
def older_server() -> Iterator[GrpcInspector]:
    """A server whose contract has no packages."""
    yield from _served(service.InspectorServicer())


def test_the_packages_with_what_is_wrong_and_what_helps(inspector: GrpcInspector) -> None:
    assert inspector.read_packages() == Packages(
        state="changed",
        problem="looper-chips does not hold what looper.lock says",
        command="looper-srv deps fetch",
        packages=(
            Package(
                "looper-chips",
                version="0.3.0",
                commit=COMMIT,
                origin="cache of this computer",
                place="github.com/donsprallo/looper-chips",
                is_direct=True,
                problem="does not hold what looper.lock says",
            ),
        ),
    )


def test_an_older_server_answers_as_for_every_call_it_lacks(older_server: GrpcInspector) -> None:
    with pytest.raises(SimulationUnreachableError, match="not implemented"):
        older_server.read_packages()


def test_a_state_of_a_newer_server_keeps_its_number() -> None:
    message = contract.PackageList()
    message.MergeFromString(b"\x08\x63")

    assert packages_of(message).state == "99"


def test_a_model_and_a_device_name_their_package(inspector: GrpcInspector) -> None:
    (model,) = inspector.list_models()
    node = contract.BoardNode(
        kind=contract.BoardNode.DEVICE, package_text="from looper-chips 0.3.0"
    )

    assert (model.origin, model.package) == ("package", "looper-chips")
    assert node_of(node).package_text == "from looper-chips 0.3.0"


def test_a_failed_build_keeps_the_command() -> None:
    build = contract.BuildResult(
        failed=True, summary_text="stale", command="looper-srv deps update"
    )

    step = restart_step_of(contract.RestartView(last_build=build))

    assert (step.build_summary, step.build_command) == ("stale", "looper-srv deps update")
