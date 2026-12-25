"""The most stack each context can need, read from the code (Pro).

The bytes are those of the build the server read, which `frames_text`
names: this computer's, unless the project hands over the target's.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class StackFrame:
    """One function on the deepest path.

    Attributes:
        function: Its name.
        module: The module it lies in.
        path: The file.
        line: The line in it.
        frame_bytes: What it takes on the stack.
        note: What the server says about it, ``recursion: walk calls itself``.
    """

    function: str
    module: str = ""
    path: str = ""
    line: int = 0
    frame_bytes: int = 0
    note: str = ""


@dataclass(frozen=True)
class StackBound:
    """What one context needs at most.

    Attributes:
        context_id: The context, as `CodeContext` names it.
        kind: ``main``, ``isr``, ``startup`` or ``task``.
        title: How a reader calls it, ``Task producer``.
        is_bounded: Whether the code has a deepest path at all.
        unbounded_text: Why it has none, a recursion for example.
        worst_bytes: The deepest path in bytes; not a bound unless `is_bounded`.
        worst_text: The same, ``412 B`` or ``unbounded``.
        worst_path: That path, the context's own function first. Only of the
            context that was asked for.
        measured_bytes: The deepest the run went.
        measured_text: The same; empty without a measuring run.
        measured_path: The path the run took to it; as `worst_path`.
        gap_text: What the two differ by, in the server's words.
        limit_bytes: A task's stack as it is created; 0 when unknown.
        limit_text: The same, ``512 B · task stack``.
    """

    context_id: str
    kind: str = ""
    title: str = ""
    is_bounded: bool = False
    unbounded_text: str = ""
    worst_bytes: int = 0
    worst_text: str = ""
    worst_path: tuple[StackFrame, ...] = ()
    measured_bytes: int = 0
    measured_text: str = ""
    measured_path: tuple[StackFrame, ...] = ()
    gap_text: str = ""
    limit_bytes: int = 0
    limit_text: str = ""


@dataclass(frozen=True)
class StackBounds:
    """Every context's bound, and what they need together.

    Attributes:
        bounds: One per context.
        total_bytes: The main loop's and the deepest ISR's together.
        total_text: The same, ``main 412 B + deepest ISR 96 B = 508 B``.
        size_bytes: The main stack's size of architecture.toml; 0 without.
        size_text: The same with the share used.
        frames_text: Where the frame sizes come from.
        host_hint: What this computer's frame sizes are worth on the target;
            empty with the target's.
        is_complete: Whether every file was read for this answer.
        note: Why there is nothing to show, in the server's words; else empty.
    """

    bounds: tuple[StackBound, ...] = ()
    total_bytes: int = 0
    total_text: str = ""
    size_bytes: int = 0
    size_text: str = ""
    frames_text: str = ""
    host_hint: str = ""
    is_complete: bool = False
    note: str = ""

    def of(self, context_id: str) -> StackBound:
        """The bound of the context of that id.

        Raises:
            KeyError: If there is none; the message names what there is.
        """
        for one in self.bounds:
            if one.context_id == context_id:
                return one
        known = ", ".join(one.context_id for one in self.bounds) or self.note or "none"
        raise KeyError(f"no context {context_id!r}; the contexts: {known}")
