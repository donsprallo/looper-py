"""The switch matrix's recorded stream judged here as looper-srv judges it (stage D).

``fixtures/switch_matrix_events.json`` is the stream of looper-docs'
fixture switch_matrix over 50 ms with K12 welded from the start, read from
a looper-srv of main (2026-12-20) as the contract's JSON: K1 closes at
10 ms and bounces, swaps to K5 at 20/21 ms, and K1 and K5 together join IN1
and IN2 from 40 ms, bouncing into a run of shorts and broken rules.

Two references: the runtime's own break-before-make rule (``OUT*``,
0.5 ms), whose TIMING marks are in the stream, and the verdicts of srv's
scenario over the same run (conformance test_switching_scenarios.py).
"""

from __future__ import annotations

import json
from pathlib import Path

from google.protobuf.json_format import ParseDict

from looper.domain.checks.switching_checks import (
    NoRuleBroken,
    PathConnected,
    PathNeverConnected,
    WithinBudget,
)
from looper.domain.model import Observation
from looper.domain.model.break_before_make import gap_breaks
from looper.domain.model.switching_marks import SwitchingMarkKind, SwitchingRecord
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.switching_translation import mark_of

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "switch_matrix_events.json"

#: The network's rule in looper.toml: break_before_make = "OUT*", min_gap_ms = 0.5.
MIN_GAP_US = 500


def _record() -> SwitchingRecord:
    events = json.loads(FIXTURE.read_text(encoding="utf-8"))
    marks = tuple(mark_of(ParseDict(event, contract.Event())) for event in events)
    return SwitchingRecord(("SW1",), 0, (), marks)


def _observed() -> Observation:
    return Observation(
        samples=(), exchanges=(), timings=(), elapsed_seconds=0.05, switching=_record()
    )


def test_the_stream_bounces() -> None:
    marks = _record().marks

    assert any(mark.bounce for mark in marks)
    assert len([mark for mark in marks if mark.kind is SwitchingMarkKind.GROUP]) > 20


def test_break_before_make_breaks_where_and_when_the_runtime_s_rule_broke() -> None:
    record = _record()
    runtime = [
        (mark.sim_us, mark.text)
        for mark in record.marks
        if mark.kind is SwitchingMarkKind.TIMING and "changed partners" in mark.text
    ]

    judged = [
        (one.at_us, f"{one.net} changed partners {one.gap_us} µs apart")
        for one in gap_breaks(record, "OUT*", MIN_GAP_US)
    ]

    assert len(judged) == len(runtime) == 9
    assert judged == [(at_us, text.split(" (")[0]) for at_us, text in runtime]
    assert judged[0] == (5_001, "OUT4 changed partners 0 µs apart")
    assert (43_332, "OUT1 changed partners 25 µs apart") in judged


def test_paths_are_judged_as_srv_s_scenario_judged_them() -> None:
    observed = _observed()

    in1_out1 = PathConnected("IN1", "OUT1").evaluate(observed)
    welded = PathConnected("IN3", "OUT4").evaluate(observed)
    source_and_return = PathNeverConnected("IN1", "IN2").evaluate(observed)

    assert (in1_out1.met, in1_out1.observed) == (True, "connected at 13.25 ms")
    assert (welded.met, welded.observed) == (True, "connected at 0 µs")
    assert (source_and_return.met, source_and_return.observed) == (False, "connected at 43.25 ms")


def test_rules_and_budget_are_judged_as_srv_s_scenario_judged_them() -> None:
    observed = _observed()

    rules = NoRuleBroken("SW1").evaluate(observed)
    budget = WithinBudget().evaluate(observed)

    assert not rules.met
    assert rules.observed.startswith("17 time(s), first at 5.001 ms: OUT4 changed partners")
    assert rules.observed.endswith("(break-before-make needs 0.5 ms)")
    assert (budget.met, budget.observed) == (True, "none")
