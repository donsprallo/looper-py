"""Conditions on a bus's content, an analog level and a sequence, in the contract."""

from __future__ import annotations

import looper
from looper import (
    AnalogCondition,
    Crossing,
    Edge,
    ExchangeCondition,
    Polarity,
    SequenceCondition,
    SignalGraph,
)
from looper.domain.model import content_conditions
from looper.infrastructure.chain_translation import block_request_of
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.trigger_translation import condition_of


def test_an_exchange_written_as_the_server_s_export_keeps_every_field() -> None:
    # The positional call looper-srv's pytest export writes.
    exchange = ExchangeCondition(
        2, "UART1 rx OK", Crossing.TO_FIRMWARE, 0x50, 0xF0, False, b"OK", b"\xff\xdf", True, True
    )

    message = condition_of(exchange).exchange

    assert (message.bus_id, message.query, message.direction) == (2, "UART1 rx OK", 2)
    assert (message.HasField("address"), message.address, message.address_mask) == (
        True,
        0x50,
        0xF0,
    )
    assert (message.pattern, message.pattern_mask) == (b"OK", b"\xff\xdf")
    assert (message.extended, message.anywhere, message.in_response) == (False, True, True)


def test_an_exchange_without_an_address_matches_every_address() -> None:
    message = condition_of(
        ExchangeCondition(2, "", Crossing.EITHER, None, 0, False, b"", b"", False, False)
    )

    assert not message.exchange.HasField("address")
    assert message.exchange.direction == contract.DIRECTION_UNSPECIFIED


def test_an_analog_level_keeps_its_hysteresis_and_direction() -> None:
    analog = condition_of(AnalogCondition(7, 1.0, 0.05, Polarity.FALL)).analog

    assert (analog.channel_id, analog.level, analog.hysteresis) == (7, 1.0, 0.05)
    assert analog.direction == contract.EDGE_FALL


def test_an_exchange_in_a_chain_is_a_bus_received_block() -> None:
    graph = SignalGraph().when("ok", ExchangeCondition(2, pattern=b"OK", anywhere=True))

    request = block_request_of(graph.event_blocks[0])

    assert request.kind == "bus_received"
    assert request.block.condition.WhichOneof("kind") == "exchange"


def test_a_sequence_written_as_the_server_s_export_keeps_both_conditions() -> None:
    # The positional call looper-srv's pytest export writes.
    sequence = SequenceCondition(Edge(1, Polarity.RISE), Edge(2, Polarity.FALL), 5000, True)

    message = condition_of(sequence).sequence

    assert (message.first.edge.pin_id, message.second.edge.pin_id) == (1, 2)
    assert (message.within_us, message.second_absent) == (5000, True)


def test_the_export_s_star_import_names_the_conditions() -> None:
    names = {"ExchangeCondition", "AnalogCondition", "SequenceCondition", "Crossing", "Polarity"}
    assert names <= set(looper.__all__)
    assert looper.ExchangeCondition is content_conditions.ExchangeCondition


def test_the_names_of_the_recorded_exchange_and_the_chain_s_sequence_stay() -> None:
    assert looper.Exchange.__module__ == "looper.domain.model.readings"
    assert looper.Sequence.__module__ == "looper.domain.model.chain_scenarios"
