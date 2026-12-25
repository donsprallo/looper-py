"""Breakout messages of the contract into the domain's breakouts, and requests back.

The contract's enums are named as the domain names them, lower case without
their prefix, so a kind the server adds later fails loudly here rather than
reading as another one.
"""

from __future__ import annotations

from looper.domain.model.breakouts import (
    Breakout,
    BreakoutKind,
    BreakoutKindOption,
    BreakoutKinds,
    BreakoutOrigin,
    BreakoutOverflow,
    BreakoutProtocol,
    Breakouts,
    HostPort,
    RunBreakouts,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract

KIND_PREFIX = "BREAKOUT_KIND_"
OVERFLOW_PREFIX = "BREAKOUT_OVERFLOW_"
ORIGIN_PREFIX = "BREAKOUT_ORIGIN_"
#: The kinds a client asks for, as the contract numbers them.
KIND_VALUES = {
    BreakoutKind.COM: contract.BREAKOUT_KIND_COM,
    BreakoutKind.TCP: contract.BREAKOUT_KIND_TCP,
    BreakoutKind.PTY: contract.BREAKOUT_KIND_PTY,
    BreakoutKind.SOCKETCAND: contract.BREAKOUT_KIND_SOCKETCAND,
    BreakoutKind.SOCKETCAN: contract.BREAKOUT_KIND_SOCKETCAN,
    BreakoutKind.UDP: contract.BREAKOUT_KIND_UDP,
    BreakoutKind.TRANSPORT: contract.BREAKOUT_KIND_TRANSPORT,
}
OVERFLOW_VALUES = {
    BreakoutOverflow.HOLD: contract.BREAKOUT_OVERFLOW_HOLD,
    BreakoutOverflow.DROP: contract.BREAKOUT_OVERFLOW_DROP,
}


def kind_of(kind: int) -> BreakoutKind:
    """The domain's kind of the contract's."""
    return BreakoutKind(contract.BreakoutKind.Name(kind).removeprefix(KIND_PREFIX).lower())


def overflow_of(overflow: int) -> BreakoutOverflow:
    """The domain's overflow rule of the contract's."""
    name = contract.BreakoutOverflow.Name(overflow)
    return BreakoutOverflow(name.removeprefix(OVERFLOW_PREFIX).lower())


def kind_value(kind: BreakoutKind) -> contract.BreakoutKind:
    """The contract's kind of the domain's."""
    return KIND_VALUES[kind]


def overflow_value(overflow: BreakoutOverflow) -> contract.BreakoutOverflow:
    """The contract's overflow rule of the domain's."""
    return OVERFLOW_VALUES[overflow]


def breakout_kinds_of(message: contract.BreakoutKinds) -> BreakoutKinds:
    """What a bus can be broken out as on this computer."""
    return BreakoutKinds(
        title=message.title,
        bus_id=message.bus_id,
        bus_label=message.bus_label,
        uart_port=message.uart_port,
        kinds=tuple(_option_of(option) for option in message.kinds),
        ports=tuple(_host_port_of(port) for port in message.ports),
        overflow_text=message.overflow_text,
        footer_text=message.footer_text,
        existing_breakout_id=message.existing_breakout_id,
        existing_text=message.existing_text,
    )


def _option_of(option: contract.BreakoutKindOption) -> BreakoutKindOption:
    return BreakoutKindOption(
        kind=kind_of(option.kind),
        name_text=option.name_text,
        description_text=option.description_text,
        available=option.available,
        reason_text=option.reason_text,
        guide_url=option.guide_url,
        licence_text=option.licence_text,
        overflows=tuple(overflow_of(overflow) for overflow in option.overflows),
        preselected=option.preselected,
        number_text=option.number_text,
    )


def _host_port_of(port: contract.HostPort) -> HostPort:
    return HostPort(
        kind=kind_of(port.kind),
        name=port.name,
        partner=port.partner,
        state_text=port.state_text,
        free=port.free,
        real=port.real,
        preselected=port.preselected,
    )


def breakouts_of(message: contract.BreakoutsState) -> Breakouts:
    """Every breakout, with the revision of the listing."""
    return Breakouts(
        revision=message.revision,
        breakouts=tuple(breakout_of(view) for view in message.breakouts),
    )


def breakout_of(view: contract.BreakoutView, notice_text: str = "") -> Breakout:
    """One breakout as the host node shows it; `notice_text` from the reply that made it."""
    return Breakout(
        breakout_id=view.breakout_id,
        bus_id=view.bus_id,
        bus_label=view.bus_label,
        kind=kind_of(view.kind),
        uart_port=view.uart_port,
        bus_kind=view.bus_kind,
        overflow=overflow_of(view.overflow),
        origin=BreakoutOrigin(
            contract.BreakoutOrigin.Name(view.origin).removeprefix(ORIGIN_PREFIX).lower()
        ),
        origin_text=view.origin_text,
        where_text=view.where_text,
        state_text=view.state_text,
        program_text=view.program_text,
        clients=view.clients,
        count_in=view.count_in,
        count_out=view.count_out,
        unit=view.unit,
        waiting_on_host=view.waiting_on_host,
        dropped_in=view.dropped_in,
        not_taken_out=view.not_taken_out,
        traffic_text=view.traffic_text,
        notes_text=view.notes_text,
        instruction_text=view.instruction_text,
        hover_text=view.hover_text,
        toml_text=view.toml_text,
        via_text=view.via_text,
        failed=view.failed,
        closable=view.closable,
        close_text=view.close_text,
        port=view.port,
        number=view.number,
        link=view.link,
        opened_at_us=view.opened_at_us,
        notice_text=notice_text,
        protocol=(
            BreakoutProtocol.SLCAN
            if view.protocol == contract.BREAKOUT_PROTOCOL_SLCAN
            else BreakoutProtocol.RAW
        ),
        listen_only=view.listen_only,
        hosting_device=view.hosting_device,
        listen_address=view.listen_address,
        peer=view.peer,
        refused_in=view.refused_in,
    )


def run_breakouts_of(message: contract.RunState) -> RunBreakouts:
    """What the run's header says about the breakouts."""
    return RunBreakouts(
        open_breakouts=message.open_breakouts,
        clock_text=message.breakout_clock_text,
        clock_hover_text=message.breakout_clock_hover_text,
        traffic_text=message.breakout_traffic_text,
        traffic_hover_text=message.breakout_traffic_hover_text,
    )
