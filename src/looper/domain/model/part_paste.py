"""A part starter put into a signal graph as one group with the part flag (device page stage 2).

A starter's graph is the window's clipboard document (``looper_graph``): its
blocks named as the editor names them, its pins and inputs left empty. This
pastes it the way the window does -- every block in one new group, keyed
``<group>.<id>`` -- and binds the blocks that drive or read a port to the
ports given, in the order the blocks come. What the part does on the device
is the server's to say; this only translates the editor's words.
"""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from dataclasses import replace
from typing import TYPE_CHECKING, Any

from looper.domain.model.chain_blocks import ChainGroup
from looper.domain.model.signal_parts import NodeOutput, SignalNodeKind
from looper.domain.model.signal_waves import Signal

if TYPE_CHECKING:
    from looper.domain.model.signal_graph import SignalGraph
    from looper.domain.model.signal_starters import Starter

#: The blocks that stand at a port, in the order a part's ports are given.
PORT_BLOCKS = frozenset({"pin_target", "target", "pin", "channel"})

#: The editor's operations and the kinds they are.
OPERATION_KINDS = {
    "add": SignalNodeKind.ADD,
    "subtract": SignalNodeKind.SUBTRACT,
    "multiply": SignalNodeKind.MULTIPLY,
    "divide": SignalNodeKind.DIVIDE,
    "abs": SignalNodeKind.ABS,
    "min": SignalNodeKind.MIN,
    "max": SignalNodeKind.MAX,
}


def group_key_of(name: str) -> str:
    """The key of a part's group, made of its name: ``Hall sensors`` is ``hall_sensors``."""
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_") or "part"


def add_part(graph: SignalGraph, starter: Starter, name: str, ports: Sequence[int]) -> SignalGraph:
    """`graph` with the starter's blocks as the part `name`, its port blocks bound to `ports`.

    Raises:
        ValueError: If the starter is no part starter, its graph cannot be
            read, or `ports` does not give one port to each block at one.
    """
    if not starter.part:
        raise ValueError(f"{starter.display_name or starter.name} is no part starter")
    document = json.loads(starter.graph_text or "{}")
    nodes: list[dict[str, Any]] = list(document.get("nodes", []))
    at_ports = [node for node in nodes if node.get("kind") in PORT_BLOCKS]
    if len(at_ports) != len(ports):
        raise ValueError(f"{name} stands at {len(at_ports)} ports; {len(ports)} were given")
    group = group_key_of(name)
    bound = {int(node["id"]): port for node, port in zip(at_ports, ports, strict=True)}
    inputs = _inputs(document.get("links", []), group)
    for node in nodes:
        identity = int(node["id"])
        graph = _pasted(graph, node, (group, inputs.get(identity, []), bound.get(identity, 0)))
    part = ChainGroup(group, name, enabled=True, part=True, part_starter=starter.name)
    return replace(graph, groups=(*graph.groups, part))


def _inputs(links: list[dict[str, Any]], group: str) -> dict[int, list[NodeOutput]]:
    """What each block reads, by its id, in the order of its inputs."""
    fed: dict[int, dict[int, NodeOutput]] = {}
    for link in links:
        read = NodeOutput(f"{group}.{int(link['from'])}", int(link.get("output", 0)))
        fed.setdefault(int(link["to"]), {})[int(link["port"])] = read
    return {identity: [ports[port] for port in sorted(ports)] for identity, ports in fed.items()}


def _pasted(
    graph: SignalGraph, node: dict[str, Any], placed: tuple[str, list[NodeOutput], int]
) -> SignalGraph:
    """One block of the clipboard as a step of the graph."""
    group, reads, port = placed
    key = f"{group}.{int(node['id'])}"
    kind = str(node.get("kind", ""))
    if kind in OPERATION_KINDS:
        return graph.operation(key, OPERATION_KINDS[kind], *reads, group=group)
    if kind in {"pin_target", "target", "probe"}:
        return _sink(graph, node, reads[0], port)
    return _source(graph, node, (key, group, reads, port))


def _sink(graph: SignalGraph, node: dict[str, Any], read: NodeOutput, port: int) -> SignalGraph:
    """A block that ends a line: an Input pin, an Input or a probe."""
    kind = node["kind"]
    if kind == "pin_target":
        return graph.drive_pin(port, read.node, read.output)
    if kind == "target":
        return graph.drive(port, read.node, read.output)
    return graph.probe(str(node["name"]), read.node, read.output)


def _source(
    graph: SignalGraph, node: dict[str, Any], placed: tuple[str, str, list[NodeOutput], int]
) -> SignalGraph:
    """A block that reads a port or runs a model: a Pin, a Channel, a model."""
    key, group, reads, port = placed
    kind = node["kind"]
    if kind == "model":
        return graph.model(key, str(node["name"]), reads, group=group)
    if kind == "pin":
        return graph.pin(key, port, bool(node.get("hold_pulses", False)), group=group)
    if kind == "channel":
        return graph.channel(key, port, group=group)
    return _made(graph, node, (key, group, reads))


def _made(
    graph: SignalGraph, node: dict[str, Any], placed: tuple[str, str, list[NodeOutput]]
) -> SignalGraph:
    """A block that makes a value: a generator, a panel value, a comparator."""
    key, group, reads = placed
    kind = node["kind"]
    if kind == "generator":
        fields = ("waveform", "amplitude", "offset", "frequency_hz", "phase_degrees")
        signal = Signal(**{field: node[field] for field in fields})
        return graph.generator(key, signal, group=group)
    if kind == "panel_value":
        valued = graph.value(key, float(node.get("value", 0.0)), group=group)
        return valued.title(key, str(node["name"]))
    if kind == "compare":
        hysteresis, below = float(node.get("hysteresis", 0.0)), bool(node.get("below", False))
        return graph.compare(key, reads[0], float(node["level"]), hysteresis, below, group=group)
    raise ValueError(f"a part cannot hold the editor's block {kind!r}")
