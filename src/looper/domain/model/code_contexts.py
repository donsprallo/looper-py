"""The contexts the firmware's code runs in and what they share, as the Architect reads them (Pro).

Read from the code, not from a run; every text and id is the server's.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CodeContext:
    """One context: the main loop, an ISR, a task, the start-up.

    Attributes:
        context_id: ``main``, ``startup``, ``task/producer``, ``isr/TIM2``.
        kind: ``main``, ``isr``, ``startup`` or ``task``.
        title: How a reader calls it, ``ISR TIM2``.
        root_function: The function it begins in.
        path: The file that function lies in.
        line: The line in it.
        origin_text: What names it a context, ``xTaskCreate app.c:68``.
        priority_text: ``priority 2``; empty when unknown.
        stack_text: A task's stack as the creating call gives it, ``128
            words (xTaskCreate)``; empty for any other context.
        reach_text: What it reaches, ``reaches 7 functions in 3 modules …``.
        note: What the reading cannot promise, such as calls through a pointer.
    """

    context_id: str
    kind: str = ""
    title: str = ""
    root_function: str = ""
    path: str = ""
    line: int = 0
    origin_text: str = ""
    priority_text: str = ""
    stack_text: str = ""
    reach_text: str = ""
    note: str = ""


@dataclass(frozen=True)
class SharedAccess:
    """One place in the code that touches a shared variable.

    Attributes:
        context_id: The context it runs in.
        function: The function it lies in.
        kind_text: ``reads``, ``writes`` or ``read-modify-write``.
        path: The file.
        line: The line in it.
        is_locked: Whether a lock the server knows is held there.
        lock_text: Which one, in the server's words.
    """

    context_id: str
    function: str = ""
    kind_text: str = ""
    path: str = ""
    line: int = 0
    is_locked: bool = False
    lock_text: str = ""


@dataclass(frozen=True)
class SharedVariable:
    """A variable more than one context touches.

    Attributes:
        variable: Its name.
        module: The module it lies in.
        type_text: Its type as the code writes it, ``volatile uint32_t``.
        context_ids: The contexts that touch it.
        accesses: Every place that does.
        finding_keys: The findings about it, by the `Finding.key` of
            `Simulation.findings`; empty when nothing is wrong.
        severity: The worst of them: ``good``, ``noticeable`` or ``critical``.
    """

    variable: str
    module: str = ""
    type_text: str = ""
    is_volatile: bool = False
    is_atomic: bool = False
    context_ids: tuple[str, ...] = ()
    accesses: tuple[SharedAccess, ...] = ()
    finding_keys: tuple[str, ...] = ()
    severity: str = ""


@dataclass(frozen=True)
class CodeContexts:
    """Every context, and what they share.

    Attributes:
        contexts: The main loop first.
        shared: The variables more than one of them touches.
        is_complete: Whether every file was read for this answer.
        note: Why there is nothing to show, in the server's words; else empty.
    """

    contexts: tuple[CodeContext, ...] = ()
    shared: tuple[SharedVariable, ...] = ()
    is_complete: bool = False
    note: str = ""

    def context(self, context_id: str) -> CodeContext:
        """The context of that id.

        Raises:
            KeyError: If there is none; the message names what there is.
        """
        for one in self.contexts:
            if one.context_id == context_id:
                return one
        known = ", ".join(one.context_id for one in self.contexts) or self.note or "none"
        raise KeyError(f"no context {context_id!r}; the contexts: {known}")

    def shared_variable(self, name: str) -> SharedVariable:
        """The shared variable of that name.

        Raises:
            KeyError: If no two contexts share one; the message names those they do.
        """
        for one in self.shared:
            if one.variable == name:
                return one
        known = ", ".join(one.variable for one in self.shared) or "none"
        raise KeyError(f"no variable {name!r} is shared; the shared ones: {known}")
