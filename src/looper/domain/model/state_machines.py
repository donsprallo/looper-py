"""A state machine the Architect found in the firmware's code, and its run (Pro)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MachineName:
    """A machine as the list of all of them names it.

    Attributes:
        machine_id: What the server knows it by.
        name: The variable that holds the state, ``blinky::BlinkController.state_``.
        display_name: The name, with its file when two machines share it.
    """

    machine_id: str
    name: str
    display_name: str = ""


@dataclass(frozen=True)
class MachineState:
    """One state.

    Attributes:
        name: Its name in the code.
        value: Its value, ``1``; empty when unknown.
        is_initial: Whether the machine starts in it.
        is_reached: Whether the run was in it; True as well while the machine
            is not followed.
        is_current: Whether the run is in it now; only of a followed machine.
        dwell_text: How long and how often, ``dwell 18 % · 4×``; as `is_current`.
    """

    name: str
    value: str = ""
    is_initial: bool = False
    is_reached: bool = False
    is_current: bool = False
    dwell_text: str = ""


@dataclass(frozen=True)
class MachineTransition:
    """One step the code can take.

    Attributes:
        source: The state it leaves; ``*`` for any.
        target: The state it enters.
        guard_text: All that must hold for it.
        effect_text: What the code does with it.
        function: The function it lies in.
        path: The file.
        line: The line in it.
        count: How often the run took it; None while the machine is not followed.
    """

    source: str
    target: str
    guard_text: str = ""
    effect_text: str = ""
    function: str = ""
    path: str = ""
    line: int = 0
    count: int | None = None


@dataclass(frozen=True)
class StateMachine:
    """One state machine: its states, its transitions, and the run when it is followed.

    Attributes:
        machine_id: What the server knows it by.
        name: The variable that holds the state.
        states: Its states, in the server's order.
        transitions: Its transitions.
        initial_text: Where the code sets the first state.
        is_field: Whether the state is a field of a struct or class, so that
            each object of it is a machine of its own.
        instances: For a field: the variables that hold one.
        is_followed: Whether the run is recorded for it (`Architect.follow`).
        instance: The variable followed.
        coverage_text: How much of it the run saw, in the server's words.
    """

    machine_id: str
    name: str
    states: tuple[MachineState, ...] = ()
    transitions: tuple[MachineTransition, ...] = ()
    initial_text: str = ""
    is_field: bool = False
    instances: tuple[str, ...] = ()
    is_followed: bool = False
    instance: str = ""
    coverage_text: str = ""

    @property
    def initial(self) -> str:
        """The state it starts in; empty when the code does not say."""
        return next((one.name for one in self.states if one.is_initial), "")

    @property
    def current(self) -> str:
        """The state the run is in; empty while the machine is not followed."""
        return next((one.name for one in self.states if one.is_current), "")

    @property
    def reached(self) -> tuple[str, ...]:
        """The states the run was in since it is followed; none while it is not."""
        if not self.is_followed:
            return ()
        return tuple(one.name for one in self.states if one.is_reached)

    def leads(self, source: str, target: str) -> bool:
        """Whether the code has a transition written from `source` (or ``*``) to `target`."""
        return any((one.source, one.target) == (source, target) for one in self.transitions)
