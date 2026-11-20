"""The breakout part of the scripted inspector: what it was asked to open, and a refusal."""

from __future__ import annotations

from dataclasses import replace

from looper.application.ports import SimulationRefusedError
from looper.domain.model.breakouts import (
    Breakout,
    BreakoutKind,
    BreakoutKindOption,
    BreakoutKinds,
    BreakoutRequest,
    Breakouts,
)

#: CAN1 as the server offers it: socketcand, preselected.
CAN1_KINDS = BreakoutKinds(
    title="Break out CAN1 to the host",
    bus_id=2,
    bus_label="CAN1",
    kinds=(BreakoutKindOption(BreakoutKind.SOCKETCAND, "socketcand", available=True),),
)


class ScriptedBreakouts:
    """Writes down every breakout request and answers with the view it would make."""

    def __init__(self) -> None:
        self.breakout_list = Breakouts()
        self.breakout_requests: list[BreakoutRequest] = []
        self.kinds_asked: list[tuple[int, int]] = []
        self.closed_breakouts: list[int] = []
        self.breakout_refusal = ""

    def read_breakout_kinds(self, bus_id: int, uart_port: int) -> BreakoutKinds:
        self.kinds_asked.append((bus_id, uart_port))
        return CAN1_KINDS

    def read_breakouts(self) -> Breakouts:
        return self.breakout_list

    def open_breakout(self, request: BreakoutRequest) -> Breakout:
        return self._made(request)

    def change_breakout(self, request: BreakoutRequest) -> Breakout:
        return self._made(request)

    def close_breakout(self, breakout_id: int) -> str:
        self._refuse_breakout_if_asked()
        self.closed_breakouts.append(breakout_id)
        return f"Closed breakout {breakout_id} on the host."

    def _made(self, request: BreakoutRequest) -> Breakout:
        self._refuse_breakout_if_asked()
        self.breakout_requests.append(request)
        breakout = Breakout(
            breakout_id=request.breakout_id or len(self.breakout_requests),
            bus_id=request.bus_id,
            bus_label="",
            kind=request.kind,
            uart_port=request.uart_port,
            overflow=request.overflow,
            port=request.port,
            number=request.number or 27000,
            link=request.link,
        )
        self.breakout_list = replace(
            self.breakout_list, breakouts=(*self.breakout_list.breakouts, breakout)
        )
        return breakout

    def _refuse_breakout_if_asked(self) -> None:
        if self.breakout_refusal:
            raise SimulationRefusedError(self.breakout_refusal)
