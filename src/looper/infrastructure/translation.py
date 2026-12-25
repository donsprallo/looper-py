"""Contract messages, turned into the values of the domain.

One function per message, and each takes only the fields a check or the
simulation facade reads. What is left out is not lost: it is still on the
message, for whoever wants to draw it.
"""

from __future__ import annotations

from collections.abc import Iterable

from looper.domain.model import (
    Bus,
    BusMessage,
    CallTiming,
    Channel,
    ClockMode,
    Description,
    EventPage,
    Exchange,
    Halt,
    HeapSite,
    HeapUsage,
    MemoryUsage,
    Pin,
    RunStatus,
    Sample,
    Signal,
    Variable,
    Watch,
)
from looper.domain.model.event_loss import EventLoss, RingCount
from looper.infrastructure import (
    breakout_translation,
    bus_decoder_translation,
    call_site_translation,
    ethernet_translation,
    footprint_translation,
    interrupt_translation,
    mark_translation,
    pwm_translation,
    rtt_translation,
    switching_translation,
    time_model_translation,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.signal_translation import signal_view_of

#: The origin the server gives a function measured at the adapter boundary.
#: The timings it answers with also rank the profiled firmware functions,
#: which say nothing about whether anything stood behind an adapter call.
ADAPTER_ORIGIN = "adapter"

CLOCK_MODES = {
    contract.CLOCK_MODE_HELD: ClockMode.HELD,
    contract.CLOCK_MODE_PACED: ClockMode.PACED,
    contract.CLOCK_MODE_MAX: ClockMode.MAX,
}

DIRECTIONS = {
    contract.DIRECTION_OUTBOUND: "outbound",
    contract.DIRECTION_INBOUND: "inbound",
}


def description_of(message: contract.Description) -> Description:
    """What the server is attached to."""
    return Description(
        contract_version=message.contract_version,
        firmware_name=message.firmware_name,
        definition_path=message.definition_path,
        reads_the_build=message.reads_the_build,
        edition="pro" if message.license.edition == contract.EDITION_PRO else "free",
        licence_note=message.license.note,
        pro_parts=tuple(part.name for part in message.license.parts if part.unlocked),
        time_models=time_model_translation.time_models_of(message.time_models),
        capabilities=capabilities_of(message.capabilities),
    )


def capabilities_of(numbers: Iterable[int]) -> tuple[str, ...]:
    """The capabilities by name, ``pwm`` for CAPABILITY_PWM; an unknown number is left out."""
    known = set(contract.Capability.values())
    return tuple(
        contract.Capability.Name(number).removeprefix("CAPABILITY_").lower()
        for number in numbers
        if number in known
    )


def run_status_of(message: contract.RunState) -> RunStatus:
    """Where the clock is and how it goes."""
    return RunStatus(
        now_us=message.now_us,
        clock_mode=CLOCK_MODES[message.mode],
        epoch=message.epoch,
        next_event_seq=message.next_event_seq,
        target_us=message.target_us,
        hold_reason=message.hold_reason,
        power_cut_text=message.power_cut_text,
        pace_ratio=message.pace_ratio,
        behind_us=message.behind_us,
        slipped_us=message.slipped_us,
        time_model=time_model_translation.active_time_model_of(message),
        bench_text=message.bench_text,
        peer_stop_text=message.peer_stop_text,
        bench_chip_text=message.bench_chip_text,
        bench_chip_hover_text=message.bench_chip_hover_text,
        breakouts=breakout_translation.run_breakouts_of(message),
        halt=halt_of(message),
        life_text=message.life_text,
    )


def halt_of(message: contract.RunState) -> Halt | None:
    """Why the simulation stands, or None while it runs (looper-srv#13)."""
    if not message.HasField("halt") or message.halt.kind == contract.HALT_NONE:
        return None
    halt = message.halt
    place = (halt.place.path, halt.place.line) if halt.place.line else None
    return Halt(
        kind=contract.HaltKind.Name(halt.kind).removeprefix("HALT_").lower(),
        text=halt.text,
        short_text=halt.short_text,
        place=place,
        at_us=halt.at_us,
    )


def event_page_of(message: contract.EventBatch) -> EventPage:
    """One page of the event stream: its samples, pin changes and exchanges, and where it stands."""
    return EventPage(
        samples=tuple(_sample_of(one) for one in message.events if one.HasField("sample")),
        exchanges=exchanges_of(message),
        next_event_seq=message.next_event_seq,
        sim_now_us=message.sim_now_us,
        lost=loss_of(message.lost),
        epoch_changed=message.epoch_changed,
        resets=tuple(
            mark_translation.reset_of(one) for one in message.events if one.HasField("reset")
        ),
        flash_marks=tuple(
            mark_translation.flash_mark_of(one) for one in message.events if one.HasField("flash")
        ),
        interrupt_marks=interrupt_translation.marks_of(message),
        pwm_changes=pwm_translation.changes_of(message),
        graph_switches=tuple(
            mark_translation.graph_switch_of(one)
            for one in message.events
            if one.HasField("graph_switch")
        ),
        pin_changes=call_site_translation.pin_changes_of(message),
        rtt=rtt_translation.rtt_bytes_of(message),
        switching_marks=switching_translation.marks_of(message),
    )


def timings_of(message: contract.TimingReportView) -> tuple[CallTiming, ...]:
    """The adapter functions and how often they were called and answered."""
    return tuple(
        CallTiming(function=one.function, calls=one.calls, answered_calls=one.answered_calls)
        for one in message.entries
        if one.origin == ADAPTER_ORIGIN
    )


def memory_of(message: contract.MemoryView) -> MemoryUsage:
    """The heap, and the deepest the stack went."""
    heap = message.heap
    return MemoryUsage(
        heap=HeapUsage(
            allocations=heap.allocations,
            frees=heap.frees,
            live_bytes=heap.live_bytes,
            peak_bytes=heap.peak_bytes,
            is_watched=heap.is_watched,
            outstanding=tuple(_heap_site_of(one) for one in heap.outstanding),
        ),
        stack_bytes=message.stack.deepest_bytes,
        stack_depth=message.stack.deepest_depth,
    )


def _heap_site_of(message: contract.AllocationSiteView) -> HeapSite:
    return HeapSite(
        function=message.function,
        blocks=message.blocks,
        bytes_used=message.bytes_used,
        size_text=message.size_text,
        origin=message.origin,
        file_name=message.file_name,
    )


def pins_of(message: contract.SimulationView) -> tuple[Pin, ...]:
    """Every pin the firmware registered."""
    return tuple(
        Pin(
            pin_id=one.pin_id,
            name=one.name,
            level=one.level,
            is_drivable=one.is_drivable,
            is_driven_by_graph=one.is_driven_by_graph,
            set_by_text=one.set_by_text,
            open_drain=one.open_drain,
            pull_text=one.pull_text,
            drivers_text=one.drivers_text,
            floating=one.floating,
            drive_text=one.drive_text,
        )
        for one in message.pins
    )


def channels_of(message: contract.ChannelList) -> tuple[Channel, ...]:
    """Every analog channel, those decoded from a bus behind the firmware's own."""
    return tuple(
        Channel(
            channel_id=one.channel_id,
            name=one.name,
            unit=one.unit,
            direction=one.direction,
            value=one.value,
            is_drivable=one.is_drivable,
            display_value=one.display_value,
            is_silent=one.is_silent,
            bus_signal=bus_decoder_translation.signal_of(one),
        )
        for one in message.channels
    )


def buses_of(message: contract.BusList) -> tuple[Bus, ...]:
    """Every bus the simulation models."""
    return tuple(
        Bus(
            bus_id=one.bus_id,
            kind=one.kind,
            name=one.name,
            bitrate_bps=one.bitrate_bps,
            accepts_messages=one.accepts_messages,
            max_payload_bytes=one.max_payload_bytes,
            accepts_ethernet_frames=one.accepts_ethernet_frames,
            address_names=tuple((name.value, name.text) for name in one.address_names),
            link_up=one.link_up if one.HasField("link_up") else None,
            link_text=one.link_text,
            messages_unavailable_text=one.messages_unavailable_text,
            jobs_unavailable_text=one.jobs_unavailable_text,
        )
        for one in message.buses
    )


def variables_of(message: contract.VariableCatalogue) -> tuple[Variable, ...]:
    """The firmware's variables, as the catalogue lists them."""
    return tuple(
        Variable(
            variable_id=one.variable_id,
            path=one.path,
            name=one.name,
            encoding=one.encoding,
            byte_width=one.byte_width,
            runtime_address=one.runtime_address,
            is_writable=one.is_writable,
            bit_offset=one.bit_offset,
            bit_width=one.bit_width,
            display_type=one.display_type,
            display_address=one.display_address,
        )
        for one in message.variables
    )


def watch_of(message: contract.WatchView) -> Watch:
    """One variable that is being sampled."""
    return Watch(
        channel_id=message.channel_id,
        path=message.path,
        name=message.name,
        encoding=message.encoding,
        byte_width=message.byte_width,
        runtime_address=message.runtime_address,
        is_writable=message.is_writable,
        value=message.value,
        bit_offset=message.bit_offset,
        bit_width=message.bit_width,
        display_value=message.display_value,
        range_text=message.range_text,
        format=footprint_translation.format_of(message),
        formats=footprint_translation.offered_formats_of(message),
        format_note=message.format_note,
    )


def watches_of(message: contract.WatchList) -> tuple[Watch, ...]:
    """Every variable being sampled."""
    return tuple(watch_of(one) for one in message.watches)


def signal_request_of(channel_id: int, signal: Signal) -> contract.SignalRequest:
    """A signal for an analog input, as the contract carries it."""
    return contract.SignalRequest(channel_id=channel_id, signal=signal_view_of(signal))


def bus_message_request_of(message: BusMessage) -> contract.BusMessageRequest:
    """A message for a bus, as the contract carries it."""
    return contract.BusMessageRequest(
        message=contract.BusMessage(
            bus_id=message.bus_id,
            address=message.address,
            payload=message.payload,
            extended=message.extended,
        )
    )


def _sample_of(event: contract.Event) -> Sample:
    return Sample(
        channel_id=event.sample.channel_id,
        sim_us=event.sim_us,
        value=event.sample.value,
        event_seq=event.event_seq,
    )


def exchanges_of(message: contract.EventBatch) -> tuple[Exchange, ...]:
    """The exchanges of a page of the event stream, oldest first."""
    return tuple(_exchange_of(one) for one in message.events if one.HasField("exchange"))


def _exchange_of(event: contract.Event) -> Exchange:
    exchange = event.exchange
    return Exchange(
        bus_id=exchange.bus_id,
        sim_us=event.sim_us,
        address=exchange.address_value,
        display_address=f"0x{exchange.address_value:X}",
        direction=DIRECTIONS.get(exchange.direction, ""),
        payload=bytes(exchange.payload),
        response=bytes(exchange.response),
        length=exchange.payload_length,
        accepted=exchange.accepted,
        event_seq=event.event_seq,
        sender_device=exchange.sender_device,
        sender_text=exchange.sender_text,
        acknowledged_by_text=exchange.acknowledged_by_text,
        refused_text=exchange.refused_text,
        from_host=exchange.source == contract.SOURCE_HOST,
        host_text=exchange.host_text,
        call_site=exchange.call_site,
        late_us=exchange.late_us,
        late_text=exchange.late_text,
        ethernet=ethernet_translation.head_of(exchange),
    )


def loss_of(ranges: Iterable[contract.Lost]) -> EventLoss:
    """The lost ranges of a page, counted by where they were lost."""
    loss = EventLoss()
    for lost in ranges:
        count = lost.to_event_seq - lost.from_event_seq + 1
        loss += _counted_where(lost.reason, count)
        loss += EventLoss(
            rings=tuple(RingCount(one.ring, one.dropped, one.text) for one in lost.rings)
        )
    return loss


def _counted_where(reason: int, count: int) -> EventLoss:
    """A count of lost events under its reason."""
    if reason == contract.LOSS_REASON_RING_FULL:
        return EventLoss(in_the_ring=count)
    if reason == contract.LOSS_REASON_CLIENT_TOO_SLOW:
        return EventLoss(by_the_client=count)
    if reason == contract.LOSS_REASON_RETENTION:
        return EventLoss(by_retention=count)
    return EventLoss(unexplained=count)
