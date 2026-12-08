"""A watch's number format and the footprint on the target over gRPC, mixed into `GrpcInspector`.

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call (looper-srv#10, #12).
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from looper.application.ports import SimulationRefusedError
from looper.application.target_view_port import TargetViewInspector
from looper.domain.model.footprint import Footprint
from looper.domain.model.variables import Watch, WatchFormat
from looper.infrastructure import footprint_translation, translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

# The image pages name an image; the footprint is the cross ELF's, which is one.
RUNNING_IMAGE = contract.ImageScope()


class GrpcTargetViewCalls(TargetViewInspector):
    """``FormatWatch`` and ``ObserveFootprint``, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    def format_watch(self, channel_id: int, format: WatchFormat) -> Watch:  # noqa: A002 - the contract's word
        """Write a watch's value in another format."""
        choice = contract.WatchFormatChoice(
            channel_id=channel_id, format=footprint_translation.format_number(format)
        )
        started = self._call(self._stub.FormatWatch, choice)
        if started.ack.refusal != contract.REFUSAL_NONE:
            raise SimulationRefusedError(started.ack.refusal_text)
        return translation.watch_of(started.watch)

    def read_footprint(self) -> Footprint:
        """The firmware's size on the target."""
        return footprint_translation.footprint_of(
            self._call(self._stub.ObserveFootprint, RUNNING_IMAGE)
        )
