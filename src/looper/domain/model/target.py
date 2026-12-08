"""A board at a debug probe, as the server sees its core (board debugging, looper-srv#17).

What `looper-srv hardware` says about the chip it is attached to: whether
its core runs, stands or is gone, and where it stands. Every text is the
server's; a HIL test checks them, it does not work them out.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Target:
    """The chip at the probe and what its core does now.

    Attributes:
        chip: The chip the server attached to, ``STM32L152RETx``.
        core_state: ``running``, ``halted``, ``reset``, ``locked_up``,
            ``detached`` (no board attached; `problem_text` says why) or
            ``unspecified``.
        pc_text: Where the core stands while halted, ``0x080000c4 main.c:57``.
        halt_reason_text: Why it stands, ``halted by request at main.c:57``.
        problem_text: Why no board is attached; empty while one is.
        probe_text: The probe, ``ST-Link V2-1 (0483:3752, 066BFF54…)``.
        halted_at: The line the core stands at, ``(path, line)``, while it
            stands at a known one; None otherwise.
    """

    chip: str
    core_state: str
    pc_text: str = ""
    halt_reason_text: str = ""
    problem_text: str = ""
    probe_text: str = ""
    halted_at: tuple[str, int] | None = None
