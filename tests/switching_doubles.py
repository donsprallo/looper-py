"""The switch networks' part of the scripted inspector (circuit simulation, stage D)."""

from __future__ import annotations

from looper.application.ports import SimulationRefusedError
from looper.domain.model.switching import (
    NetGroup,
    SwitchingFault,
    SwitchingPath,
    SwitchingState,
    SwitchNetwork,
)
from looper.domain.model.switching_marks import SwitchingMark

#: SW1 with K12 welded: IN3 and OUT4 stand together.
MATRIX = SwitchingState(
    networks=(SwitchNetwork("SW1", groups=(NetGroup(("IN3", "OUT4")),)),),
    sim_us=0,
)


class ScriptedSwitching:
    """One network, the faults a test set, and the switching events of the window."""

    def __init__(self) -> None:
        self.switching_state = MATRIX
        self.switching_marks: tuple[SwitchingMark, ...] = ()
        self.switching_faults: list[SwitchingFault] = []
        self.paths_asked: list[tuple[str, str, str]] = []

    def describe_switching(self) -> SwitchingState:
        return self.switching_state

    def observe_switching(self) -> SwitchingState:
        return self.switching_state

    def query_switching_path(self, network: str, from_net: str, to_net: str) -> SwitchingPath:
        self.paths_asked.append((network, from_net, to_net))
        return SwitchingPath(
            connected=True, text=f"{from_net} → K12.1 → {to_net}", through=("K12",)
        )

    def set_switching_fault(self, fault: SwitchingFault) -> None:
        if fault.element == "K99":
            raise SimulationRefusedError("SW1 has no element K99.")
        self.switching_faults.append(fault)
