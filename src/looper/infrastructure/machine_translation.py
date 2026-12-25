"""The state machines of the project's code, from the contract into the domain."""

from __future__ import annotations

from looper.domain.model.state_machines import (
    MachineName,
    MachineState,
    MachineTransition,
    StateMachine,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def names_of(message: contract.StateMachineList) -> tuple[MachineName, ...]:
    """Every machine by its names."""
    return tuple(
        MachineName(machine_id=one.machine_id, name=one.name, display_name=one.display_name)
        for one in message.machines
    )


def machine_of(message: contract.FirmwareStateMachine) -> StateMachine:
    """One machine with its states and transitions."""
    return StateMachine(
        machine_id=message.machine_id,
        name=message.name,
        states=tuple(_state_of(one) for one in message.states),
        transitions=tuple(_transition_of(one) for one in message.transitions),
        initial_text=message.initial_text,
        is_field=message.is_field,
        instances=tuple(message.instance_choices),
        is_followed=message.observed,
        instance=message.instance,
        coverage_text=message.coverage_text,
    )


def _state_of(message: contract.MachineState) -> MachineState:
    return MachineState(
        name=message.name,
        value=message.value,
        is_initial=message.is_initial,
        is_reached=message.reached,
        is_current=message.is_current,
        dwell_text=message.dwell_text,
    )


def _transition_of(message: contract.MachineTransition) -> MachineTransition:
    return MachineTransition(
        source=message.source,
        target=message.target,
        guard_text=message.guard_text,
        effect_text=message.effect_text,
        function=message.function,
        path=message.path,
        line=message.line,
        count=message.count if message.count >= 0 else None,
    )
