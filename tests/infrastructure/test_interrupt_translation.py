"""The contract's interrupt events and the recording request, as the library reads and asks them."""

from __future__ import annotations

import pytest

from looper.domain.model.event_recording import EventRecording
from looper.infrastructure import interrupt_translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def test_an_isr_in_summary_is_its_entry_and_its_leaving() -> None:
    ran = contract.InterruptEvent(
        source_id=2, kind=contract.INTERRUPT_EVENT_RAN, latency_us=4, duration_us=10
    )
    pending = contract.InterruptEvent(source_id=1, kind=contract.INTERRUPT_EVENT_PENDING)
    page = contract.EventBatch(
        events=[
            contract.Event(sim_us=100, interrupt=ran),
            contract.Event(sim_us=120, interrupt=pending),
        ]
    )

    marks = interrupt_translation.marks_of(page)

    assert [(mark.kind, mark.sim_us, mark.source_id) for mark in marks] == [
        ("entered", 90, 2),
        ("left", 100, 2),
        ("pending", 120, 1),
    ]
    assert marks[0].latency_us == 4


def test_the_recording_is_asked_by_name_with_the_contract_s_modes() -> None:
    recording = EventRecording(
        interrupts={"*": "summary"}, dma={"SPI1_RX": "detailed"}, interrupt_ring=8, at_least=True
    )

    request = interrupt_translation.recording_request(recording)

    assert [(one.name, one.mode) for one in request.sources] == [
        ("*", contract.EVENT_RECORDING_SUMMARY)
    ]
    assert [(one.name, one.mode) for one in request.channels] == [
        ("SPI1_RX", contract.EVENT_RECORDING_DETAILED)
    ]
    assert (request.interrupt_ring, request.dma_ring, request.at_least) == (8, 0, True)


def test_a_source_carries_its_measured_rate_period_and_host_time() -> None:
    timer = contract.InterruptSourceView(
        source_id=2,
        name="TIM2",
        handled=11,
        period_us=1000,
        rate_hz=1000.0,
        period_min_us=998,
        period_max_us=1002,
        host_max_ns=830,
    )
    report = contract.InterruptReport(sources=[timer])

    source = interrupt_translation.interrupts_of(report).sources[0]

    assert (source.period_us, source.rate_hz) == (1000, 1000.0)
    assert (source.period_min_us, source.period_max_us, source.host_max_ns) == (998, 1002, 830)


def test_a_source_carries_its_line() -> None:
    systick = contract.InterruptSourceView(source_id=1, name="SysTick", line=15)
    unnumbered = contract.InterruptSourceView(source_id=2, name="TIM2")

    sources = interrupt_translation.interrupts_of(
        contract.InterruptReport(sources=[systick, unnumbered])
    ).sources

    assert [source.line for source in sources] == [15, 0]


def test_under_cycles_every_context_carries_its_load_and_each_source_its_share() -> None:
    timer = contract.InterruptSourceView(
        source_id=2, name="TIM2", load_permille=32, load_text="3.2 % CPU"
    )
    loads = [
        contract.ContextLoadView(
            context="idle", name="idle", load_permille=618, load_text="61.8 % idle"
        ),
        contract.ContextLoadView(context="isr/TIM2", name="TIM2", load_permille=32, cycles=32_000),
    ]
    report = contract.InterruptReport(
        sources=[timer],
        loads=loads,
        target_time=True,
        load_window_text="over the last 1 s of simulated time",
    )

    interrupts = interrupt_translation.interrupts_of(report)

    assert interrupts.target_time
    assert (interrupts.sources[0].load_permille, interrupts.sources[0].load_text) == (
        32,
        "3.2 % CPU",
    )
    assert interrupts.load("isr/TIM2").cycles == 32_000
    assert [load.context for load in interrupts.loads] == ["idle", "isr/TIM2"]
    assert interrupts.load_window_text == "over the last 1 s of simulated time"
    with pytest.raises(KeyError):
        interrupts.load("main")
