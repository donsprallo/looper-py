"""A part starter pasted into a graph as one group flagged as a part (device page stage 2)."""

from __future__ import annotations

import json

import pytest

from looper import SignalGraph
from looper.domain.model.signal_parts import NodeOutput, SignalNodeKind
from looper.domain.model.signal_starters import Starter

#: The potentiometer starter's graph, as looper-models defines it.
POTENTIOMETER = {
    "looper_graph": 1,
    "nodes": [
        {"id": 1, "kind": "panel_value", "position": [0, 0], "name": "Position", "value": 50.0},
        {"id": 2, "kind": "panel_value", "position": [0, 120], "name": "Gain", "value": 0.033},
        {"id": 3, "kind": "multiply", "position": [200, 0]},
        {"id": 4, "kind": "target", "position": [400, 0], "channel": ""},
    ],
    "links": [
        {"from": 1, "to": 3, "port": 0},
        {"from": 2, "to": 3, "port": 1},
        {"from": 3, "to": 4, "port": 0},
    ],
}
#: Hall sensors: an angle into the model, its three outputs onto three Input pins.
HALL = {
    "looper_graph": 1,
    "nodes": [
        {
            "id": 1,
            "kind": "generator",
            "position": [0, 0],
            "waveform": "sawtooth",
            "amplitude": 3.14,
            "offset": 3.14,
            "frequency_hz": 10.0,
            "phase_degrees": 0.0,
        },
        {"id": 2, "kind": "model", "position": [200, 0], "name": "HallSensors"},
        *({"id": 3 + at, "kind": "pin_target", "position": [400, 0], "pin": ""} for at in range(3)),
    ],
    "links": [
        {"from": 1, "to": 2, "port": 0},
        *({"from": 2, "to": 3 + at, "port": 0, "output": at} for at in range(3)),
    ],
}


def _starter(name: str, graph: dict[str, object], part: bool = True) -> Starter:
    return Starter(name, display_name=name, graph_text=json.dumps(graph), part=part)


def test_a_potentiometer_is_one_part_group_driving_the_channel_it_is_given() -> None:
    graph = SignalGraph().add_part(_starter("potentiometer", POTENTIOMETER), "Pot", [7])

    [group] = graph.groups
    assert (group.key, group.name, group.part, group.part_starter) == (
        "pot",
        "Pot",
        True,
        "potentiometer",
    )
    assert [node.key for node in graph.nodes] == ["pot.1", "pot.2", "pot.3"]
    assert all(node.group == "pot" for node in graph.nodes)
    assert graph.nodes[0].title == "Position"
    assert graph.nodes[2].inputs == (NodeOutput("pot.1"), NodeOutput("pot.2"))
    assert [(target.channel_id, target.node) for target in graph.targets] == [(7, "pot.3")]


def test_hall_sensors_drive_three_pins_from_the_model_s_three_outputs() -> None:
    graph = SignalGraph().add_part(_starter("hall_sensors", HALL), "Hall sensors", [4, 5, 6])

    assert graph.groups[0].key == "hall_sensors"
    assert graph.nodes[1].kind == SignalNodeKind.MODEL
    assert [(pin.pin_id, pin.node, pin.output) for pin in graph.pin_targets] == [
        (4, "hall_sensors.2", 0),
        (5, "hall_sensors.2", 1),
        (6, "hall_sensors.2", 2),
    ]


def test_a_part_needs_a_part_starter_and_one_port_per_block_at_one() -> None:
    with pytest.raises(ValueError, match="is no part starter"):
        SignalGraph().add_part(_starter("mains", POTENTIOMETER, part=False), "Mains", [7])
    with pytest.raises(ValueError, match="Pot stands at 1 ports; 2 were given"):
        SignalGraph().add_part(_starter("potentiometer", POTENTIOMETER), "Pot", [7, 8])
