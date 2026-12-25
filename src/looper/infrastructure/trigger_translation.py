"""Triggers between the domain and the inspector contract, both ways.

The contract numbers its enumerations; the domain names them. Both tables
are written out here, one entry per value, so that a new value in either
place fails loudly instead of meaning something else.
"""

from __future__ import annotations

from looper.domain.model import (
    BusReceived,
    BusTimeout,
    Clock,
    Comparison,
    Edge,
    EdgeWhile,
    Pattern,
    PinLevel,
    Polarity,
    Quiet,
    Start,
    Trigger,
    TriggerCondition,
    TriggerMode,
    TriggerRequest,
    TriggerState,
    Value,
    Width,
)
from looper.domain.model.content_conditions import (
    AnalogCondition,
    ExchangeCondition,
    SequenceCondition,
)
from looper.domain.model.event_conditions import Interrupt, ResetSeen
from looper.domain.model.leg_conditions import LegLevel, LegPattern
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.pwm_translation import LEGS

#: The contract's number of a leg's state.
LEG_NUMBERS = {state: number for number, state in LEGS.items()}

POLARITIES = {
    Polarity.RISE: contract.EDGE_RISE,
    Polarity.FALL: contract.EDGE_FALL,
    Polarity.ANY: contract.EDGE_ANY,
}

COMPARISONS = {
    Comparison.EQ: contract.CMP_EQ,
    Comparison.NE: contract.CMP_NE,
    Comparison.LT: contract.CMP_LT,
    Comparison.LE: contract.CMP_LE,
    Comparison.GT: contract.CMP_GT,
    Comparison.GE: contract.CMP_GE,
}

MODES = {
    TriggerMode.SINGLE: contract.TRIGGER_MODE_SINGLE,
    TriggerMode.NORMAL: contract.TRIGGER_MODE_NORMAL,
}

STATES = {
    contract.TriggerView.ARMED: TriggerState.ARMED,
    contract.TriggerView.FIRED: TriggerState.FIRED,
    contract.TriggerView.HELD: TriggerState.HELD,
    contract.TriggerView.DISARMED: TriggerState.DISARMED,
    contract.TriggerView.REFUSED: TriggerState.REFUSED,
}


def spec_of(request: TriggerRequest, armed_by: str) -> contract.TriggerSpec:
    """The request as the server is asked to arm it."""
    spec = contract.TriggerSpec(
        label=request.label,
        condition=condition_of(request.condition),
        mode=MODES[request.mode],
        pre_us=request.pre_us,
        post_us=request.post_us,
        capture_us=request.pre_us + request.post_us,
        armed_by=armed_by,
    )
    if request.replaces_trigger_id is not None:
        spec.replaces_trigger_id = request.replaces_trigger_id
    return spec


def condition_of(condition: TriggerCondition) -> contract.TriggerCondition:
    """One condition of the domain as the contract's oneof."""
    match condition:
        case Edge():
            return contract.TriggerCondition(edge=_edge_of(condition))
        case Pattern(levels):
            return contract.TriggerCondition(
                pattern=contract.PatternCondition(levels=_levels_of(levels))
            )
        case EdgeWhile(edge, levels):
            edge_while = contract.EdgeWhileCondition(edge=_edge_of(edge), levels=_levels_of(levels))
            return contract.TriggerCondition(edge_while=edge_while)
        case Width():
            return contract.TriggerCondition(width=_width_of(condition))
        case Quiet(pin_id, duration_us):
            quiet = contract.QuietCondition(pin_id=pin_id, duration_us=duration_us)
            return contract.TriggerCondition(quiet=quiet)
        case Value():
            return contract.TriggerCondition(value=_value_of(condition))
        case BusReceived(bus_id, address, mask, direction, pattern, extended):
            received = contract.BusReceivedCondition(
                bus_id=bus_id,
                address=address,
                address_mask=mask,
                direction=int(direction),  # type: ignore[arg-type]
                pattern=pattern,
                extended=extended,
            )
            return contract.TriggerCondition(bus_received=received)
        case BusTimeout(bus_id, address, duration_us, after_first, mask, extended):
            timeout = contract.BusTimeoutCondition(
                bus_id=bus_id,
                address=address,
                duration_us=duration_us,
                after_first_message=after_first,
                address_mask=mask,
                extended=extended,
            )
            return contract.TriggerCondition(bus_timeout=timeout)
        case Clock(period_us, phase_us):
            clock = contract.ClockCondition(period_us=period_us, phase_us=phase_us)
            return contract.TriggerCondition(clock=clock)
        case Start(first_life_only):
            start = contract.StartCondition(first_life_only=first_life_only)
            return contract.TriggerCondition(start=start)
        case Interrupt(source_id, on_entry):
            heard = contract.InterruptCondition(source_id=source_id, on_entry=on_entry)
            return contract.TriggerCondition(interrupt=heard)
        case ResetSeen(cause):
            seen = contract.ResetCondition(cause=cause)  # type: ignore[arg-type]
            return contract.TriggerCondition(reset=seen)
        case ExchangeCondition():
            return contract.TriggerCondition(exchange=_exchange_of(condition))
        case AnalogCondition():
            return contract.TriggerCondition(analog=_analog_of(condition))
        case SequenceCondition():
            return contract.TriggerCondition(sequence=_sequence_of(condition))
        case LegPattern(legs):
            pattern = contract.PwmLegsCondition(legs=[_leg_of(leg) for leg in legs])
            return contract.TriggerCondition(pwm_legs=pattern)


def trigger_of(view: contract.TriggerView) -> Trigger:
    """What the server said of one trigger."""
    single = view.spec.mode == contract.TRIGGER_MODE_SINGLE
    return Trigger(
        trigger_id=view.trigger_id,
        label=view.spec.label,
        description=view.description,
        state=STATES[view.state],
        mode=TriggerMode.SINGLE if single else TriggerMode.NORMAL,
        fires=view.fires,
        armed_at_us=view.armed_at_us,
        last_fired_at_us=view.last_fired_at_us,
        hold_at_us=view.hold_at_us,
        armed_by=view.spec.armed_by,
        disarmed_by=view.disarmed_by,
    )


def _edge_of(edge: Edge) -> contract.EdgeCondition:
    return contract.EdgeCondition(pin_id=edge.pin_id, polarity=POLARITIES[edge.polarity])


def _levels_of(levels: tuple[PinLevel, ...]) -> list[contract.PinLevelCondition]:
    return [contract.PinLevelCondition(pin_id=level.pin_id, high=level.high) for level in levels]


def _leg_of(leg: LegLevel) -> contract.PwmLegLevel:
    comparison = Comparison.NE if leg.negated else Comparison.EQ
    return contract.PwmLegLevel(
        name=leg.name, state=LEG_NUMBERS[leg.state], op=COMPARISONS[comparison]
    )


def _width_of(width: Width) -> contract.WidthCondition:
    return contract.WidthCondition(
        pin_id=width.pin_id,
        high=width.high,
        op=COMPARISONS[width.comparison],
        duration_us=width.duration_us,
    )


def _exchange_of(exchange: ExchangeCondition) -> contract.ExchangeCondition:
    """The exchange condition; an address left out means every address."""
    message = contract.ExchangeCondition(
        bus_id=exchange.bus_id,
        query=exchange.query,
        direction=int(exchange.direction),  # type: ignore[arg-type]
        address_mask=exchange.address_mask,
        extended=exchange.extended,
        pattern=exchange.pattern,
        pattern_mask=exchange.pattern_mask,
        anywhere=exchange.anywhere,
        in_response=exchange.in_response,
    )
    if exchange.address is not None:
        message.address = exchange.address
    return message


def _analog_of(analog: AnalogCondition) -> contract.AnalogCondition:
    return contract.AnalogCondition(
        channel_id=analog.channel_id,
        level=analog.level,
        hysteresis=analog.hysteresis,
        direction=POLARITIES[analog.direction],
    )


def _sequence_of(sequence: SequenceCondition) -> contract.SequenceCondition:
    return contract.SequenceCondition(
        first=condition_of(sequence.first),
        second=condition_of(sequence.second),
        within_us=sequence.within_us,
        second_absent=sequence.second_absent,
    )


def _value_of(value: Value) -> contract.ValueCondition:
    return contract.ValueCondition(
        channel_id=value.channel_id,
        op=COMPARISONS[value.comparison],
        value=value.value,
        mask=value.mask,
        on_change=value.on_change,
    )
