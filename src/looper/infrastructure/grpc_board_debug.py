"""A board at a debug probe over gRPC, mixed into `GrpcInspector` (looper-srv#17).

A mixin rather than more methods on `GrpcInspector`, so that both files
stay readable; it uses the inspector's stub and its one way of making a
call, which turns the server's refusals into the port's.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from looper.application.board_debug_port import BoardDebugInspector
from looper.domain.model.registers import RegisterMap, RegisterValue
from looper.domain.model.rtt import RttBlock
from looper.domain.model.target import Target
from looper.infrastructure import register_translation, rtt_translation, target_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service

EMPTY = contract.Empty()


class GrpcBoardDebugCalls(BoardDebugInspector):
    """``ObserveTarget``, the registers and RTT, over the inspector's stub."""

    _stub: service.InspectorStub

    @staticmethod
    def _call(method: Callable[[Any], Any], request: Any) -> Any:
        raise NotImplementedError

    @staticmethod
    def _taken(ack: contract.Ack) -> None:
        raise NotImplementedError

    def read_target(self) -> Target:
        """The chip and what its core does now."""
        return target_translation.target_of(self._call(self._stub.ObserveTarget, EMPTY))

    def describe_registers(self) -> RegisterMap:
        """The chip's peripherals, registers and fields from its SVD file."""
        return register_translation.register_map_of(self._call(self._stub.DescribeRegisters, EMPTY))

    def read_registers(
        self,
        register_ids: Sequence[int],
        with_side_effects: bool,  # noqa: FBT001 - the contract's flag
    ) -> tuple[RegisterValue, ...]:
        """Read registers of the map from the chip."""
        request = contract.RegisterRead(
            register_ids=list(register_ids), with_side_effects=with_side_effects
        )
        values = self._call(self._stub.ReadRegisters, request)
        return register_translation.register_values_of(values)

    def read_rtt(self) -> RttBlock:
        """The firmware's RTT control block and its channels."""
        return rtt_translation.rtt_block_of(self._call(self._stub.ObserveRtt, EMPTY))

    def write_rtt(self, channel: int, data: bytes) -> None:
        """Write bytes into a down channel; a refusal comes back with the server's sentence."""
        self._taken(self._call(self._stub.WriteRtt, rtt_translation.rtt_write_of(channel, data)))
