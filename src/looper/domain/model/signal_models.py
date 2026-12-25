"""The models a project offers the signal graph, as the server lists them.

A model is stepped by the simulation on its own clock: a motor, a filter, a
TRIAC with its load. What a model is called, what it takes and gives, where
a library lists it and the words that find it all come from the server;
nothing here is worked out.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ModelParameter:
    """One parameter of a model, with the value it has when none is given.

    Attributes:
        name: What the model calls it.
        default_value: What it is when a graph leaves it out.
        unit: What it is measured in; empty for nothing.
        lowest: The lowest value the model accepts; None where it says nothing.
        highest: The highest value the model accepts; None where it says nothing.
        description: What it does, in the model's words; empty where it says nothing.
    """

    name: str
    default_value: float
    unit: str = ""
    lowest: float | None = None
    highest: float | None = None
    description: str = ""


@dataclass(frozen=True)
class SignalModel:
    """A model the project offers the signal graph.

    Attributes:
        name: What a model node names it with.
        description: What it is, in the model's own words.
        inputs: What its inputs are called, in order.
        outputs: What its outputs are called, in order.
        parameters: Its parameters and their defaults.
        kind: ``linear`` or ``state``.
        origin: ``project``, ``built_in``, ``schematic`` or ``package``;
            a newer server may say more.
        problem: Why it cannot be used; empty when it can.
        group: The heading a library lists it under, such as ``Power
            switches``; empty for none.
        keywords: Words a search finds it by besides its name, such as ``dimmer``.
        edge_outputs: The outputs that say when within a step they switched,
            such as ``("zero_cross",)``: a comparator or a pin the graph drives
            from one gets its edge to the microsecond, not on the step.
        edges_text: What that means, in the server's words; empty for none.
        gate_inputs: The inputs that follow the switches of a PWM leg edge by
            edge within a step, such as ``("leg_a", "leg_b", "leg_c")``: each
            takes a `SignalGraph.pwm_leg` or a value node and nothing else.
        gates_text: What that means, in the server's words; empty for none.
        package: The package it is from, ``looper-chips``; empty for any other.
    """

    name: str
    description: str = ""
    inputs: tuple[str, ...] = ()
    outputs: tuple[str, ...] = ()
    parameters: tuple[ModelParameter, ...] = ()
    kind: str = ""
    origin: str = ""
    problem: str = ""
    group: str = ""
    keywords: tuple[str, ...] = ()
    edge_outputs: tuple[str, ...] = ()
    edges_text: str = ""
    gate_inputs: tuple[str, ...] = ()
    gates_text: str = ""
    package: str = ""

    def output(self, name: str) -> int:
        """The position of an output, for `SignalGraph.drive` and `SignalGraph.drive_pin`.

        Raises:
            ValueError: If the model has no output of that name.
        """
        if name not in self.outputs:
            raise ValueError(f"model {self.name} has no output {name!r}; it has {self.outputs}")
        return self.outputs.index(name)
