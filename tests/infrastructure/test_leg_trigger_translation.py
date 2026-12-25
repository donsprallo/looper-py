"""A condition on the states of PWM legs, in the contract (looper-srv#117)."""

from __future__ import annotations

import pytest

from looper import LegLevel, LegPattern, PwmLeg, SequenceCondition, SignalGraph
from looper.infrastructure.chain_translation import block_request_of
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.trigger_translation import condition_of


@pytest.mark.parametrize(
    ("state", "number"),
    [
        (PwmLeg.CHOP, contract.PWM_LEG_STATE_CHOP),
        (PwmLeg.CHOP_HIGH, contract.PWM_LEG_STATE_CHOP_HIGH),
        (PwmLeg.HIGH, contract.PWM_LEG_STATE_HIGH),
        (PwmLeg.LOW, contract.PWM_LEG_STATE_LOW),
        (PwmLeg.OFF, contract.PWM_LEG_STATE_OFF),
    ],
)
def test_every_state_has_the_contract_s_number(state: PwmLeg, number: int) -> None:
    (leg,) = condition_of(LegPattern((LegLevel("W", state),))).pwm_legs.legs

    assert (leg.pwm_id, leg.name, leg.state, leg.op) == (0, "W", number, contract.CMP_EQ)


def test_any_state_but_one_is_not_equal() -> None:
    legs = (LegLevel("U", PwmLeg.LOW), LegLevel("W", PwmLeg.OFF, negated=True))

    message = condition_of(LegPattern(legs)).pwm_legs

    assert [(leg.name, leg.op) for leg in message.legs] == [
        ("U", contract.CMP_EQ),
        ("W", contract.CMP_NE),
    ]


def test_no_leg_at_all_is_still_a_condition_on_legs_for_the_server_to_refuse() -> None:
    assert condition_of(LegPattern(())).WhichOneof("kind") == "pwm_legs"


def test_a_sequence_takes_it_as_either_part() -> None:
    floats, low = (LegPattern((LegLevel("W", state),)) for state in (PwmLeg.OFF, PwmLeg.LOW))

    sequence = condition_of(SequenceCondition(floats, low, 2_000)).sequence

    assert sequence.first.pwm_legs.legs[0].state == contract.PWM_LEG_STATE_OFF
    assert sequence.second.pwm_legs.legs[0].state == contract.PWM_LEG_STATE_LOW


def test_a_chain_sends_it_to_the_server_which_refuses_it() -> None:
    graph = SignalGraph().when("floats", LegPattern((LegLevel("W", PwmLeg.OFF),)))

    assert block_request_of(graph.event_blocks[0]).block.condition.pwm_legs.legs[0].name == "W"
