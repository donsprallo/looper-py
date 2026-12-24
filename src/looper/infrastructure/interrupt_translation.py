"""The contract's interrupt and DMA messages, as the library's readings."""

from __future__ import annotations

from collections.abc import Mapping

from looper.domain.model.dma import DmaChannel, DmaChannels
from looper.domain.model.event_recording import EventRecording
from looper.domain.model.interrupt_facts import InterruptMark, RunFindingReading
from looper.domain.model.interrupts import ContextLoad, InterruptLock, Interrupts, InterruptSource
from looper.domain.model.race import RaceCoverage
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def interrupts_of(report: contract.InterruptReport) -> Interrupts:
    """The report as readings."""
    return Interrupts(
        sources=tuple(_source(source) for source in report.sources),
        lock=InterruptLock(
            disabled_now=report.lock.disabled_now,
            sections=report.lock.sections,
            longest_us=report.lock.longest_us,
            total_us=report.lock.total_us,
        ),
        installed=report.installed,
        note=report.note,
        target_time=report.target_time,
        loads=tuple(_load(load) for load in report.loads),
        load_window_text=report.load_window_text,
    )


def _load(load: contract.ContextLoadView) -> ContextLoad:
    return ContextLoad(
        context=load.context,
        name=load.name,
        load_permille=load.load_permille,
        load_text=load.load_text,
        cycles=load.cycles,
    )


def _source(source: contract.InterruptSourceView) -> InterruptSource:
    return InterruptSource(
        source_id=source.source_id,
        name=source.name,
        kind_text=source.kind_text,
        handler=source.handler,
        line=source.line,
        priority=source.priority,
        enabled=source.enabled,
        pending=source.pending,
        raised=source.raised,
        handled=source.handled,
        lost=source.lost,
        latency_max_us=source.latency_max_us,
        latency_mean_us=source.latency_mean_us,
        duration_max_us=source.duration_max_us,
        duration_mean_us=source.duration_mean_us,
        period_us=source.period_us,
        rate_hz=source.rate_hz,
        period_min_us=source.period_min_us,
        period_max_us=source.period_max_us,
        host_max_ns=source.host_max_ns,
        is_raisable=source.is_raisable,
        state_text=source.state_text,
        load_permille=source.load_permille,
        load_text=source.load_text,
    )


#: The contract's words for the kinds of interrupt event.
EVENT_KINDS = {
    contract.INTERRUPT_EVENT_PENDING: "pending",
    contract.INTERRUPT_EVENT_ENTERED: "entered",
    contract.INTERRUPT_EVENT_LEFT: "left",
    contract.INTERRUPT_EVENT_LOST: "lost",
    contract.INTERRUPT_EVENT_LOCKED: "locked",
    contract.INTERRUPT_EVENT_STORM: "storm",
}
SEVERITIES = {
    contract.TIER_GOOD: "note",
    contract.TIER_NOTICEABLE: "noticeable",
    contract.TIER_CRITICAL: "critical",
}


def marks_of(message: contract.EventBatch) -> tuple[InterruptMark, ...]:
    """The interrupt events of a page; an ISR recorded in summary is its entry and its leaving."""
    return tuple(
        mark for one in message.events if one.HasField("interrupt") for mark in _marks_of(one)
    )


def _marks_of(event: contract.Event) -> tuple[InterruptMark, ...]:
    """One mark, or the entry and the leaving an ISR in summary stands for."""
    interrupt = event.interrupt

    def mark(kind: str, sim_us: int) -> InterruptMark:
        return InterruptMark(
            sim_us=sim_us,
            source_id=interrupt.source_id,
            kind=kind,
            latency_us=interrupt.latency_us,
            duration_us=interrupt.duration_us,
            by_race=interrupt.by_race,
        )

    if interrupt.kind == contract.INTERRUPT_EVENT_RAN:
        return (
            mark("entered", max(0, event.sim_us - interrupt.duration_us)),
            mark("left", event.sim_us),
        )
    return (mark(EVENT_KINDS.get(interrupt.kind, "pending"), event.sim_us),)


#: The contract's words for the modes of recording.
RECORDING_MODES = {
    "off": contract.EVENT_RECORDING_OFF,
    "summary": contract.EVENT_RECORDING_SUMMARY,
    "detailed": contract.EVENT_RECORDING_DETAILED,
}


def recording_request(recording: EventRecording) -> contract.EventRecordingRequest:
    """What to record, as the contract asks it."""

    def choices(named: Mapping[str, str]) -> list[contract.EventRecordingChoice]:
        return [
            contract.EventRecordingChoice(name=name, mode=RECORDING_MODES[mode])
            for name, mode in named.items()
        ]

    return contract.EventRecordingRequest(
        sources=choices(recording.interrupts),
        channels=choices(recording.dma),
        interrupt_ring=recording.interrupt_ring,
        dma_ring=recording.dma_ring,
        at_least=recording.at_least,
    )


def findings_of(message: contract.RunFindingList) -> tuple[RunFindingReading, ...]:
    """The run's findings, in the server's words."""
    return tuple(
        RunFindingReading(
            kind=one.kind,
            title=one.title,
            severity=SEVERITIES.get(one.severity, "critical"),
            occurrences=one.occurrences,
            check_text=one.check_text,
            source_id=one.source_id,
            dma_id=one.dma_id,
        )
        for one in message.findings
    )


def raise_request(source_id: int, after_us: int) -> contract.InterruptRaise:
    """Pending a source, now or so long after the server takes it."""
    if after_us <= 0:
        return contract.InterruptRaise(source_id=source_id)
    return contract.InterruptRaise(source_id=source_id, when=contract.When(after_us=after_us))


#: The contract's words for the guard over a channel's buffer.
GUARDS = {
    contract.DMA_GUARD_OFF: "off",
    contract.DMA_GUARD_PRECISE: "precise",
    contract.DMA_GUARD_COARSE: "coarse",
    contract.DMA_GUARD_DOWNGRADED: "downgraded",
    contract.DMA_GUARD_UNAVAILABLE: "unavailable",
    contract.DMA_GUARD_DEBUGGER: "debugger",
    contract.DMA_GUARD_STACK: "stack",
    contract.DMA_GUARD_LOCKED: "locked",
}


def dma_of(report: contract.DmaReport) -> DmaChannels:
    """The channels as readings."""
    return DmaChannels(
        channels=tuple(_channel(one) for one in report.channels),
        installed=report.installed,
        note=report.note,
    )


def _channel(channel: contract.DmaChannelView) -> DmaChannel:
    return DmaChannel(
        dma_id=channel.dma_id,
        name=channel.name,
        peripheral_text=channel.peripheral_text,
        direction=channel.direction,
        mode=channel.mode,
        running=channel.running,
        buffer_name=channel.buffer_name,
        buffer_bytes=channel.buffer_bytes,
        length=channel.length,
        width=channel.width,
        position=channel.position,
        announced=channel.announced,
        laps=channel.laps,
        elements=channel.elements,
        overruns=channel.overruns,
        unclaimed=channel.unclaimed,
        guard=GUARDS.get(channel.guard, "off"),
        guard_text=channel.guard_text,
        neighbours=tuple(channel.neighbours),
        state_text=channel.state_text,
    )


def race_of(view: contract.RaceView) -> RaceCoverage:
    """The race mode as a reading."""
    return RaceCoverage(
        on=view.on,
        source=view.source_name,
        points_seen=view.points_seen,
        points_covered=view.points_covered,
        cycles=view.cycles,
        text=view.coverage_text,
        uncovered=tuple(place.what for place in view.uncovered),
    )
