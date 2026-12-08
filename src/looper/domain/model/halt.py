"""Why a simulation stands, as one value for every way it can stand (looper-srv#13).

A debugger at a breakpoint, a watchpoint, a step, a run to a line, a halt
asked for, a SINGLE trigger, the end of a run for or until a time, a loop
step, the break on an image's start, a fault, a hang or another device of
the bench: the server says which, in a sentence, and where the firmware
stands when it stands at a line. A test checks *why* the simulation stands
with it, not only that it does.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Halt:
    """Why the simulation stands.

    Attributes:
        kind: ``request``, ``breakpoint``, ``watchpoint``, ``step``,
            ``loop_step``, ``run_to``, ``trigger``, ``time_limit``,
            ``image_break``, ``fault``, ``hang`` or ``bench``.
        text: The server's sentence, ``Breakpoint 2 at app.c:73 (hit 5)``.
        short_text: The header's chip, ``BP 2``, ``UNTIL 5 s``.
        place: Where the firmware stands, ``(path, line)``, when it stands at
            a line; None otherwise.
        at_us: The simulated time it stands at.
    """

    kind: str
    text: str
    short_text: str = ""
    place: tuple[str, int] | None = None
    at_us: int = 0
