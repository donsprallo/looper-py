"""The things one can expect of PWM legs: a phase's states and a motor's commutation (free).

Both read the joint states of the window (`commutation.joint_states`), and
both are about an order without gaps. A lost change or a reset within the
window would leave a gap nobody sees, so neither is met then: the outcome
says what was lost.

That the dead time was never violated is nothing to expect here: a leg
cannot violate it, so such a check could never fail. Compare
`PwmOutput.deadtime_ns` with what the switches' data sheet asks for.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from looper.domain.checks.check import Check
from looper.domain.model import Observation, Outcome
from looper.domain.model.commutation import JointState, joint_states
from looper.domain.model.pwm import PwmWindow
from looper.domain.model.pwm_legs import JointLegs, PwmLeg

NANOSECONDS_PER_MILLISECOND = 1_000_000

#: The ring of the simulation that holds the changes, as the server names it.
PWM_RING = "pwm"
#: How many states a failure lists before it only counts the rest.
LISTED_STATES = 12


def _time_text(since_ns: int) -> str:
    """``13.332 ms``, to the nanosecond where the time has one."""
    return f"{since_ns / NANOSECONDS_PER_MILLISECOND:.6f}".rstrip("0").rstrip(".") + " ms"


def _windows(observed: Observation, names: Sequence[str]) -> list[PwmWindow] | str:
    """The legs' windows, or why there is one missing."""
    windows: list[PwmWindow] = []
    for name in names:
        window = observed.pwm_windows.get(name)
        if window is None:
            listed = observed.pwm_outputs.names
            return f"no PWM output named {name!r}; the contract lists {listed}"
        if not window.start.complementary:
            return f"{name} is no PWM leg: it has no complementary = true in contract.toml"
        windows.append(window)
    return windows


def _states(observed: Observation, names: Sequence[str]) -> tuple[JointState, ...] | str:
    """The legs' joint states over the window, or why their order cannot be judged."""
    windows = _windows(observed, names)
    if isinstance(windows, str):
        return windows
    return _gap(observed) or joint_states(windows)


def _gap(observed: Observation) -> str:
    """Why the order of the changes cannot be judged; empty when it can."""
    if observed.resets:
        reset = observed.resets[0]
        return f"not judged, the firmware was reset within the window ({reset.cause})"
    if observed.lost.may_include(PWM_RING):
        return f"not judged, changes may be missing{observed.lost.note()}"
    return ""


@dataclass(frozen=True)
class TakesLegs(Check):
    """A leg takes some states one straight after the other, once in the window at least."""

    name: str
    legs: JointLegs

    def __post_init__(self) -> None:
        """Refuse a sequence no leg could take or every leg takes."""
        if not self.legs:
            raise ValueError("takes_legs needs at least one state")
        if any(one is other for one, other in zip(self.legs, self.legs[1:], strict=False)):
            raise ValueError("two equal states in a row are one state: name it once")

    def evaluate(self, observed: Observation) -> Outcome:
        """Look for the states as one stretch of what the leg did."""
        expected = f"{_words(self.legs)}, one straight after the other"
        states = _states(observed, (self.name,))
        if isinstance(states, str):
            return Outcome(self.name, expected, states, met=False)
        taken = tuple(state.legs[0] for state in states)
        for at in range(len(taken) - len(self.legs) + 1):
            if taken[at : at + len(self.legs)] == self.legs:
                seen = f"taken from {_time_text(states[at].since_ns)}{observed.lost.note()}"
                return Outcome(self.name, expected, seen, met=True)
        return Outcome(self.name, expected, f"only {_words(taken) or 'no change'}", met=False)


def _words(legs: Sequence[PwmLeg | None]) -> str:
    """``chop, off, low``, a long list cut short."""
    listed = ", ".join(leg.value if leg else "unknown" for leg in legs[:LISTED_STATES])
    more = len(legs) - LISTED_STATES
    return f"{listed} and {more} more" if more > 0 else listed


@dataclass(frozen=True)
class CommutationFollows(Check):
    """Every joint state of the phases is the one after its predecessor in a cyclic table.

    Attributes:
        phases: The legs' names, in the order the table's states are written.
        sequence: The table; its last step is followed by its first.
        at_least: How many commutations the window has to hold.
    """

    phases: tuple[str, ...]
    sequence: tuple[JointLegs, ...]
    at_least: int

    def __post_init__(self) -> None:
        """Refuse a table that does not say which step follows which."""
        if len(set(self.phases)) != len(self.phases) or len(self.phases) < 2:
            raise ValueError("a commutation is about two or more different phases")
        if len(self.sequence) < 2 or len(set(self.sequence)) != len(self.sequence):
            raise ValueError("a commutation table has two or more steps, each of them once")
        for step in self.sequence:
            if len(step) != len(self.phases):
                raise ValueError(f"each step needs {len(self.phases)} states, one per phase")
            if set(step) == {PwmLeg.OFF}:
                raise ValueError("a step in which every phase floats drives nothing")

    def evaluate(self, observed: Observation) -> Outcome:
        """Walk the joint states and stop at the first that is not the next step."""
        subject = f"commutation of {', '.join(self.phases)}"
        expected = (
            f"{len(self.sequence)} steps in their order, {self.at_least} commutations or more"
        )
        states = _states(observed, self.phases)
        if isinstance(states, str):
            return Outcome(subject, expected, states, met=False)
        driven = _driven(states)
        broken = self._first_break(driven)
        if broken:
            return Outcome(subject, expected, broken, met=False)
        commutations = len(driven) - 1
        seen = f"{commutations} commutations in order{observed.lost.note()}"
        return Outcome(subject, expected, seen, met=commutations >= self.at_least)

    def _first_break(self, states: tuple[JointState, ...]) -> str:
        """The first state that is not the step after the one before it; empty for none."""
        if not states:
            return "no phase driven in the window"
        if states[0].legs not in self.sequence:
            at = _time_text(states[0].since_ns)
            return f"{self._name_of(states[0])} at {at}, expected a step of the table first"
        for done, (before, after) in enumerate(zip(states, states[1:], strict=False)):
            wanted = (self._step(before) + 1) % len(self.sequence)
            if after.legs != self.sequence[wanted]:
                return (
                    f"{self._name_of(before)} followed at {_time_text(after.since_ns)} by "
                    f"{self._name_of(after)}{self._distance(before, after)}, "
                    f"expected {self._name_of(JointState(0, self.sequence[wanted]))}; "
                    f"commutations in order before it: {done}"
                )
        return ""

    def _step(self, state: JointState) -> int:
        return self.sequence.index(state.legs)

    def _name_of(self, state: JointState) -> str:
        """``step 2 (U chop, V off, W low)``, or the states alone when they are no step."""
        pairs = zip(self.phases, state.legs, strict=True)
        legs = ", ".join(f"{phase} {leg.value if leg else 'unknown'}" for phase, leg in pairs)
        if state.legs in self.sequence:
            return f"step {self._step(state) + 1} ({legs})"
        return f"no step of the table ({legs})"

    def _distance(self, before: JointState, after: JointState) -> str:
        """`` – one step back``, `` – 2 steps skipped``, or nothing for what is no step."""
        if after.legs not in self.sequence:
            return ""
        ahead = (self._step(after) - self._step(before)) % len(self.sequence)
        if ahead == len(self.sequence) - 1:
            return " – one step back"
        return f" – {ahead - 1} step{'s' if ahead > 2 else ''} skipped"


def _driven(states: tuple[JointState, ...]) -> tuple[JointState, ...]:
    """The states from the first on in which a phase is driven: a motor at rest has no step yet."""
    first = next((at for at, state in enumerate(states) if not state.floats), len(states))
    return states[first:]
