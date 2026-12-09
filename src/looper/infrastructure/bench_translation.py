"""The contract's bench messages as the domain's bench."""

from __future__ import annotations

from looper.domain.model.bench import (
    BenchDevice,
    BenchMark,
    BenchMode,
    BenchPhase,
    BenchState,
    JoinBusChoice,
    JoinCandidate,
    JoinCandidates,
    JoinedBus,
    JoinKind,
)
from looper.domain.model.bench_board import (
    BenchBoard,
    BenchCard,
    BenchCardPort,
    BenchRail,
    BenchTap,
)
from looper.domain.model.bench_wires import BenchPinWire, JoinPinChoice
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def bench_state_of(state: contract.BenchState) -> BenchState:
    """The bench as the server sees it."""
    return BenchState(
        revision=state.revision,
        revision_text=state.revision_text,
        phase=phase_of(state.phase),
        name=state.name,
        title=state.title,
        devices=tuple(device_of(device) for device in state.devices),
        buses=tuple(joined_bus_of(bus) for bus in state.buses),
        waiting_for_text=state.waiting_for_text,
        waiting_share_text=state.waiting_share_text,
        failed_text=state.failed_text,
        step_text=state.step_text,
        restart_text=state.restart_text,
        marks=tuple(BenchMark(one.sim_us, one.device, one.life, one.text) for one in state.marks),
        file_path=state.file_path,
        speed_text=state.speed_text,
        traffic_text=state.traffic_text,
        wires=tuple(wire_of(wire) for wire in state.wires),
        mode=BenchMode.LOOSE if state.mode == contract.BENCH_MODE_LOOSE else BenchMode.EXACT,
        quantum_us=state.quantum_us,
        mode_text=state.mode_text,
    )


def phase_of(phase: int) -> BenchPhase:
    """``BENCH_PHASE_ON_BENCH`` as `BenchPhase.ON_BENCH`."""
    return BenchPhase(contract.BenchPhase.Name(phase).removeprefix("BENCH_PHASE_").lower())


def device_of(device: contract.BenchDevice) -> BenchDevice:
    """One device of the bench."""
    return BenchDevice(
        name=device.name,
        mcu=device.mcu,
        where_text=device.where_text,
        state_text=device.state_text,
        now_us=device.now_us,
        now_text=device.now_text,
        leader=device.leader,
        this_device=device.this_device,
        address=device.address,
        index=device.index,
        fault=device.fault,
        hover_text=device.hover_text,
        windows=device.windows,
        cost_text=device.cost_text,
    )


def joined_bus_of(bus: contract.JoinedBus) -> JoinedBus:
    """One joined bus of this device."""
    return JoinedBus(
        bus_id=bus.bus_id,
        label=bus.label,
        join=bus.join,
        peers_text=bus.peers_text,
        bitrate=bus.bitrate,
        frames=bus.frames,
        text=bus.text,
        kind=join_kind_of(bus.kind),
        uart_port=bus.uart_port,
        late_frames=bus.late_frames,
        late_text=bus.late_text,
        host_text=bus.host_text,
    )


def wire_of(wire: contract.BenchPinWire) -> BenchPinWire:
    """One pin wire of the bench at this device."""
    return BenchPinWire(
        join=wire.join,
        from_device=wire.from_device,
        from_pin_id=wire.from_pin_id,
        from_pin=wire.from_pin,
        to_device=wire.to_device,
        to_pin_id=wire.to_pin_id,
        to_pin=wire.to_pin,
        delay_us=wire.delay_us,
        delay_text=wire.delay_text,
        outgoing=wire.outgoing,
        level_text=wire.level_text,
        edges=wire.edges,
        text=wire.text,
        hover_text=wire.hover_text,
    )


def join_kind_of(kind: int) -> JoinKind:
    """``JOIN_KIND_UART`` as `JoinKind.UART`."""
    return JoinKind(contract.JoinKind.Name(kind).removeprefix("JOIN_KIND_").lower())


def join_candidates_of(listing: contract.JoinCandidates) -> JoinCandidates:
    """What the Join dialog shows."""
    return JoinCandidates(
        title=listing.title,
        candidates=tuple(candidate_of(one) for one in listing.candidates),
        speed_text=listing.speed_text,
    )


def candidate_of(candidate: contract.JoinCandidate) -> JoinCandidate:
    """One other server, joinable or not."""
    return JoinCandidate(
        instance_id=candidate.instance_id,
        address=candidate.address,
        firmware_name=candidate.firmware_name,
        definition_path=candidate.definition_path,
        joinable=candidate.joinable,
        reason_text=candidate.reason_text,
        buses=tuple(choice_of(bus) for bus in candidate.buses),
        joining_text=candidate.joining_text,
        pins=tuple(pin_choice_of(pin) for pin in candidate.pins),
        bench_name=candidate.bench_name,
    )


def pin_choice_of(pin: contract.JoinPinChoice) -> JoinPinChoice:
    """One pin of the other server, for a wire."""
    return JoinPinChoice(
        pin_id=pin.pin_id,
        label=pin.label,
        is_input=pin.is_input,
        preselected=pin.preselected,
        reason_text=pin.reason_text,
    )


def choice_of(bus: contract.JoinBusChoice) -> JoinBusChoice:
    """One bus of the other server."""
    return JoinBusChoice(
        bus_id=bus.bus_id,
        label=bus.label,
        text=bus.text,
        bitrate=bus.bitrate,
        preselected=bus.preselected,
        mismatch_text=bus.mismatch_text,
        uart_port=bus.uart_port,
        format_text=bus.format_text,
    )


def bench_board_of(view: contract.BenchBoardView) -> BenchBoard:
    """The Bench page as the server answers it."""
    return BenchBoard(
        revision=view.revision,
        title=view.title,
        now_text=view.now_text,
        cards=tuple(card_of(card) for card in view.cards),
        rails=tuple(rail_of(rail) for rail in view.rails),
        wires=tuple(wire_of(wire) for wire in view.wires),
        empty_text=view.empty_text,
    )


def card_of(card: contract.BenchCard) -> BenchCard:
    """One device of the Bench page."""
    return BenchCard(
        device=card.device,
        mcu=card.mcu,
        index=card.index,
        this_device=card.this_device,
        leader=card.leader,
        where_text=card.where_text,
        windows=card.windows,
        state_text=card.state_text,
        fault=card.fault,
        cost_text=card.cost_text,
        hover_text=card.hover_text,
        ports=tuple(
            BenchCardPort(port.key, port.label, port.is_input, port.level_text, port.joined)
            for port in card.ports
        ),
    )


def rail_of(rail: contract.BenchRail) -> BenchRail:
    """One join of the Bench page."""
    return BenchRail(
        join=rail.join,
        kind=join_kind_of(rail.kind),
        title=rail.title,
        taps=tuple(
            BenchTap(tap.device, tap.port_key, tap.text, tap.host, tap.hover_text)
            for tap in rail.taps
        ),
        traffic_text=rail.traffic_text,
        hover_text=rail.hover_text,
    )
