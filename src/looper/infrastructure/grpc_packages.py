"""The project's packages over gRPC, mixed into `GrpcInspector`."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.package_port import PackageInspector
from looper.domain.model.packages import Package, Packages
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcPackageCalls(PackageInspector):
    """``ListPackages``, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def read_packages(self) -> Packages:
        """Every package, and whether the next build finds them."""
        return packages_of(self._call(self._stub.ListPackages, contract.Empty()))


def packages_of(message: contract.PackageList) -> Packages:
    """The list as the server has it."""
    return Packages(
        state=_state_of(message.state),
        problem=message.problem_text,
        more_problems=message.more_problems,
        command=message.command,
        packages=tuple(_package_of(one) for one in message.packages),
        empty_text=message.empty_text,
    )


def _state_of(number: int) -> str:
    """``lock_stale`` for PACKAGES_STATE_LOCK_STALE; a newer server's state as its number."""
    name = contract.PackagesState.DESCRIPTOR.values_by_number.get(number)
    return name.name.removeprefix("PACKAGES_STATE_").lower() if name else str(number)


def _package_of(message: contract.PackageView) -> Package:
    return Package(
        name=message.name,
        version=message.version_text,
        commit=message.commit,
        origin=message.origin_text,
        place=message.place_text,
        address=message.address,
        folder=message.folder_path,
        provides_text=message.provides_text,
        provides_detail_text=message.provides_detail_text,
        asked_text=message.asked_text,
        brought_by_text=message.brought_by_text,
        is_direct=message.direct,
        problem=message.problem_text,
    )
