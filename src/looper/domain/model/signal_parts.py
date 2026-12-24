"""The parts a signal graph is made of: its nodes, and what they drive and record.

`SignalGraph` puts them together one call at a time; each part is a plain
value that goes out field for field as the contract's request. Whether
they hold together -- a key read before it is made, an output pin as a
target, a negative hysteresis -- is the simulation's to say.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum

from looper.domain.model.requests import Signal


class SignalNodeKind(StrEnum):
    """What one node of the graph does, by the name the contract gives it.

    ``COMPARE``, ``ABS``, ``MIN`` and ``MAX`` need a server whose runtime
    plans the graph's edges (capability ``graph_edges``), ``SELECT`` and
    ``SAMPLE_HOLD`` one whose runtime selects and samples (capability
    ``signal_logic``), ``SUM``, ``SET_SIGNAL``, ``READ_SIGNAL`` and an
    operation of more than two inputs one whose runtime switches groups
    (capability ``graph_groups``), ``LIMIT`` and ``SLEW_RATE`` one whose
    runtime limits signals (capability ``signal_limits``), ``UNIT_DELAY``
    one with feedback (capability ``signal_feedback``), ``PWM`` one with PWM
    legs (capability ``pwm_legs``); an older one refuses them with a
    sentence that says so.
    """

    GENERATOR = "generator"
    CHANNEL = "channel"
    PIN = "pin"
    WATCH = "watch"
    ADD = "add"
    SUBTRACT = "subtract"
    MULTIPLY = "multiply"
    DIVIDE = "divide"
    MODEL = "model"
    VALUE = "value"
    COMPARE = "compare"
    ABS = "abs"
    MIN = "min"
    MAX = "max"
    SELECT = "select"
    SAMPLE_HOLD = "sample_hold"
    SUM = "sum"
    SET_SIGNAL = "set_signal"
    READ_SIGNAL = "read_signal"
    LIMIT = "limit"
    SLEW_RATE = "slew_rate"
    UNIT_DELAY = "unit_delay"
    PWM = "pwm"


class SampleMode(StrEnum):
    """When a sample and hold node takes its input, by the contract's word."""

    #: At each rising edge of the trigger.
    RISING = "rising"
    #: At each falling edge of the trigger.
    FALLING = "falling"
    #: It follows its input while the trigger is high and holds it from the falling edge on.
    TRACK = "track"
    #: At each chain action Sample naming it; it has no trigger (signals stage 3, S3-4).
    EVENT = "event"


#: A generator's fields a link may replace, by `SignalGraph.generator`'s
#: keyword, as the contract names them. Which of them a waveform lets be
#: linked is the server's to say.
LINKABLE_FIELDS = {
    "offset": "offset",
    "amplitude": "amplitude",
    "frequency": "frequency_hz",
    "duty": "duty",
    "phase": "phase_degrees",
}


#: The kinds that combine two inputs or more -- up to the server's limit of
#: 8 -- into one value; a sum adds or subtracts each by its sign.
MANY_INPUT_OPERATIONS = frozenset(
    {
        SignalNodeKind.ADD,
        SignalNodeKind.MULTIPLY,
        SignalNodeKind.MIN,
        SignalNodeKind.MAX,
        SignalNodeKind.SUM,
    }
)

#: The kinds that combine exactly two inputs: a subtract is a sum ``+ -``.
TWO_INPUT_OPERATIONS = frozenset({SignalNodeKind.SUBTRACT, SignalNodeKind.DIVIDE})

#: The kinds that combine two inputs or more into one value.
OPERATIONS = MANY_INPUT_OPERATIONS | TWO_INPUT_OPERATIONS

#: The kinds that make one value out of one input.
ONE_INPUT_OPERATIONS = frozenset({SignalNodeKind.ABS})


@dataclass(frozen=True)
class NodeOutput:
    """One output of a node, as another node reads it.

    Attributes:
        node: The key of the node read.
        output: Which of its outputs, counted from zero; only a model has more than one.
    """

    node: str
    output: int = 0


#: What a test may name an input with: a node's key for its first output,
#: or a `NodeOutput` for any other.
InputSpec = str | NodeOutput


@dataclass(frozen=True)
class CompareSettings:
    """What a comparator compares its input with, by the chain Threshold's rule.

    Above, it goes to one when the input rises above the threshold, and back
    to zero only when it falls below the threshold minus the hysteresis;
    below mirrors it.

    Attributes:
        level: The threshold, in the unit of the input; unused while `linked`.
        hysteresis: How far back past the threshold the input must go
            before the output returns.
        below: One while the input is below the threshold, instead of above.
        linked: The threshold is the comparator's second input, not `level`.
        check_us: Where no edge can be planned ahead -- noise or a divide
            upstream -- how often the input is checked; 0 is the server's Auto.
    """

    level: float = 0.0
    hysteresis: float = 0.0
    below: bool = False
    linked: bool = False
    check_us: int = 0


@dataclass(frozen=True)
class SampleSettings:
    """When a sample and hold node takes its input, and what it gives before.

    A trigger is high from 0.5 up; one high when the graph is installed is
    no edge.

    Attributes:
        mode: At the trigger's rising or falling edge, or tracking while it is high.
        initial: What it gives before its first sample.
    """

    mode: SampleMode = SampleMode.RISING
    initial: float = 0.0


@dataclass(frozen=True)
class LimitSettings:
    """Where a limit holds its input: ``min(max(in, low), high)``.

    Each limit is a number or, linked, the signal at the limit's next input
    -- the low one first -- as a comparator's threshold is. A low limit
    above the high one is no refusal: the limit gives the low one, and the
    server warns of it.

    Attributes:
        low: The low limit, in the unit of the input; unused while `low_linked`.
        high: The high limit; unused while `high_linked`.
        low_linked: The low limit is the input after ``in``.
        high_linked: The high limit is the input after ``in`` and a linked low limit.
    """

    low: float = 0.0
    high: float = 0.0
    low_linked: bool = False
    high_linked: bool = False


@dataclass(frozen=True)
class SlewSettings:
    """How fast a slew rate may follow its input, in units of the input per second.

    Attributes:
        rise: The fastest it rises; above zero, else the server refuses it.
        fall: The fastest it falls; zero falls as fast as it rises.
    """

    rise: float = 0.0
    fall: float = 0.0


@dataclass(frozen=True)
class UnitDelaySettings:
    """How a unit delay delays: it gives at each step what it took at the step before.

    Attributes:
        step_us: One step, in microseconds; 0 is Auto: the smallest step of a
            model in its loop, else 100 µs (the server says which in
            `GraphNodeState.resolution_text`).
        initial: What it gives before it gives what it took at its first step.
    """

    step_us: int = 0
    initial: float = 0.0


@dataclass(frozen=True)
class SignalNode:
    """One node of the graph.

    Attributes:
        key: What the test calls it; unique within the graph.
        kind: What it does.
        signal: What a generator produces.
        source: The channel, pin or watch channel a source node reads; the
            PWM output, by `PwmOutput.pwm_id`, whose switches a leg node follows.
        inputs: What the node reads, in order: the operands of an
            operation, the inputs of a model, a comparator's input and its
            linked threshold, a select's three, a sample and hold node's
            input and trigger, a limit's input and its linked limits, the
            signals of a generator's linked fields.
        model: The model a model node stands for, as `SignalModel.name` names it.
        parameters: The values its parameters are given, by name; one left
            out keeps the model's default.
        interpreted: Step the model in Python even if it could be compiled,
            so that a breakpoint in it is reached.
        value: What a value node gives until `Simulation.set_graph_value`
            changes it.
        parameter_sources: Parameters of a model node another node gives,
            by parameter name: the key of a value node or a constant
            generator. One given here overrides the same name in `parameters`.
        compare: What a comparator compares with.
        linked_fields: A generator's fields that take their value from a
            signal, by the contract's name: ``inputs[i]`` feeds
            ``linked_fields[i]``.
        sample: When a sample and hold node samples.
        hold_pulses: A pin source that a model reads as 1 at its step when
            the pin was high at any instant since the step before, so that a
            pulse shorter than the step is not missed.
        group: The key of the group it is in, empty for none. While the
            group is off the block is left out, and so is what it feeds
            over plain links; groups do not nest.
        label: The label a set signal writes or a read signal reads.
        switched_off: The block alone is saved as switched off.
        title: What the person calls the block, for the server's sentences
            alone (``Sensor A is off``).
        negated_inputs: A sum: per input, whether it is subtracted; empty
            adds every input.
        limit: Where a limit holds its input.
        slew: How fast a slew rate follows its input.
        delay: How a unit delay delays.
    """

    key: str
    kind: SignalNodeKind
    signal: Signal = Signal()
    source: int = 0
    inputs: tuple[NodeOutput, ...] = ()
    model: str = ""
    parameters: tuple[tuple[str, float], ...] = ()
    interpreted: bool = False
    value: float = 0.0
    parameter_sources: tuple[tuple[str, str], ...] = ()
    compare: CompareSettings = CompareSettings()
    linked_fields: tuple[str, ...] = ()
    sample: SampleSettings = SampleSettings()
    hold_pulses: bool = False
    group: str = ""
    label: str = ""
    switched_off: bool = False
    title: str = ""
    negated_inputs: tuple[bool, ...] = ()
    limit: LimitSettings = LimitSettings()
    slew: SlewSettings = SlewSettings()
    delay: UnitDelaySettings = UnitDelaySettings()


@dataclass(frozen=True)
class SignalTarget:
    """An analog input the graph drives.

    Attributes:
        channel_id: The input channel driven.
        node: The key of the node that drives it.
        output: Which of the node's outputs; only a model has more than one.
    """

    channel_id: int
    node: str
    output: int = 0


class PinPull(StrEnum):
    """The board's pull an open-drain pin target names (signals stage 3, S3-5)."""

    #: None of its own: the firmware's pull counts, and without one the line floats.
    FIRMWARE = "firmware"
    #: A pull-up on the board, where the firmware names none.
    UP = "up"
    #: A pull-down on the board, where the firmware names none.
    DOWN = "down"


@dataclass(frozen=True)
class SignalPinTarget:
    """A digital input pin the graph drives: high while the node gives 0.5 or more.

    The graph comes first on such a pin: a drive from a test does nothing
    while the graph drives it, and the pin keeps its last level when the
    graph lets go.

    Attributes:
        pin_id: The input pin driven.
        node: The key of the node that drives it, usually a comparator.
        output: Which of the node's outputs; only a model has more than one.
        open_drain: Pull the pin low below 0.5 and let go from 0.5 up,
            beside every other driver of the line -- the firmware's
            open-drain output, a test's drive -- none of which comes first.
        pull: The board's pull of an open-drain target.
    """

    pin_id: int
    node: str
    output: int = 0
    open_drain: bool = False
    pull: PinPull = PinPull.FIRMWARE


@dataclass(frozen=True)
class SignalProbe:
    """A node output recorded as a trace of its own, without driving anything.

    Attributes:
        name: What the test calls it; unique within the graph. The trace
            channel follows the name; `Simulation.probe` looks it up.
        node: The key of the node watched.
        output: Which of the node's outputs.
        sample_us: Microseconds between two records, on the probe's own
            clock; 0 is Auto, which the server chooses from what feeds it.
    """

    name: str
    node: str
    output: int = 0
    sample_us: int = 0


def outputs_of(inputs: Iterable[InputSpec]) -> tuple[NodeOutput, ...]:
    """The inputs as outputs of nodes, a bare key standing for the first output."""
    return tuple(NodeOutput(one) if isinstance(one, str) else one for one in inputs)
