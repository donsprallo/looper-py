"""The call-site calls over gRPC, mixed into `GrpcInspector`.

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any

from looper.application.call_site_port import CallSiteInspector
from looper.domain.model.call_sites import CallSite
from looper.infrastructure import call_site_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service


class GrpcCallSiteCalls(CallSiteInspector):
    """Naming the lines of call sites, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def resolve_call_sites(self, call_sites: Iterable[int]) -> tuple[CallSite, ...]:
        """The lines of the running image's call sites."""
        request = contract.CallSiteRequest(call_sites=list(call_sites))
        answer = self._call(self._stub.ResolveCallSites, request)
        return call_site_translation.call_sites_of(answer)
