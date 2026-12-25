"""What the Architect reads from the project's code, as a test asks for it (Pro).

    architect = simulation.architect
    assert architect.stack().of("task/producer").worst_bytes < 512

Each reading waits until the server has read every file, for up to
`wait_seconds`, and says in `is_complete` whether it got that far.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import TYPE_CHECKING

from looper.application.code_reading import complete, until_complete
from looper.application.ports import SimulationRefusedError
from looper.domain.model.code_contexts import CodeContexts
from looper.domain.model.code_functions import CodeFunctions
from looper.domain.model.module_usage import RunUsage
from looper.domain.model.stack_bounds import StackBounds
from looper.domain.model.state_machines import MachineName, StateMachine

if TYPE_CHECKING:
    from looper.application.ports import Inspector

#: How long a reading waits for the server to have read the project.
WAIT_SECONDS = 60.0


class Architect:
    """The project's contexts, stack bounds, functions and state machines.

    Every call raises `ProFeatureLockedError` without a licence for the
    Architect, and `SimulationRefusedError` when the server does not read
    the project's code. What the Architect finds wrong is
    `Simulation.findings`.
    """

    def __init__(self, inspector: Inspector) -> None:
        self._inspector = inspector

    def contexts(self, wait_seconds: float = WAIT_SECONDS) -> CodeContexts:
        """The main loop, the ISRs and the tasks, and the variables they share."""
        return complete(self._inspector.read_code_contexts, wait_seconds)

    def stack(self, context_id: str = "main", wait_seconds: float = WAIT_SECONDS) -> StackBounds:
        """The most stack each context can need.

        Args:
            context_id: The context whose deepest path comes with it.
            wait_seconds: How long to wait for every file to be read.
        """
        return complete(lambda: self._inspector.read_stack_bounds(context_id), wait_seconds)

    def functions(self, wait_seconds: float = WAIT_SECONDS) -> CodeFunctions:
        """Every function of the project with its measures."""
        return complete(self._inspector.read_code_functions, wait_seconds)

    def module_usage(self, name: str = "", wait_seconds: float = WAIT_SECONDS) -> RunUsage:
        """Which modules the run used so far, by the calls of their public functions.

        Needs the counting build, ``looper.run(..., counting=True)``; any
        other answers with `RunUsage.is_counting` False and a note.

        Args:
            name: Every module when empty. Else a module's path from the
                source root, a part of it (``general-nvm-storage`` is every
                module in a folder of that name), or a layer, ``layer:bsp``.
            wait_seconds: How long to wait for every file to be read.

        Raises:
            SimulationRefusedError: For a name that means no module.
        """
        usage = self._inspector.read_module_usage(name)
        if not usage.is_counting:
            return usage
        return until_complete(lambda: self._inspector.read_module_usage(name), wait_seconds)

    def state_machine(self, name: str, wait_seconds: float = WAIT_SECONDS) -> StateMachine:
        """The state machine the variable `name` holds, as it stands now.

        Args:
            name: The variable, ``blinky::BlinkController.state_``; the
                window's name with the file when two machines share it.
            wait_seconds: How long to wait for every file to be read.

        Raises:
            SimulationRefusedError: If there is not exactly one of that name;
                the message lists the machines there are.
        """
        # The list of machines does not say whether it is complete; the functions do.
        is_complete = self.functions(wait_seconds).is_complete
        names = self._inspector.read_machine_names()
        found = tuple(one for one in names if name in (one.name, one.display_name))
        if len(found) == 1:
            return self._inspector.read_machine(found[0].machine_id)
        partial = "" if is_complete else " (not every file was read yet)"
        raise SimulationRefusedError(
            f"not one state machine is named {name!r}; there is: {_listed(found or names)}{partial}"
        )

    def follow(self, name: str, instance: str = "") -> StateMachine:
        """Record from now on which states a machine is in; the machine as it stands.

        Read it again with `state_machine` after the clock went on: `current`,
        `reached`, and each transition's `count`.

        Args:
            name: The machine, as for `state_machine`.
            instance: For a machine on a field: the variable to follow,
                ``blinky::controller.state_``. Not needed when there is one.

        Raises:
            SimulationRefusedError: If there is no such machine, several
                variables hold it and none was named, or the server refuses it.
        """
        machine = self.state_machine(name)
        self._inspector.follow_machine(machine.machine_id, instance or _only_instance(machine))
        return self._inspector.read_machine(machine.machine_id)


def _only_instance(machine: StateMachine) -> str:
    """The variable to follow when the test named none."""
    if not machine.is_field:
        return machine.name
    if len(machine.instances) == 1:
        return machine.instances[0]
    known = ", ".join(machine.instances) or "the server found none"
    raise SimulationRefusedError(f"{machine.name} is a field; name the instance: {known}")


def _listed(names: Iterable[MachineName]) -> str:
    return ", ".join(one.display_name or one.name for one in names) or "none"
