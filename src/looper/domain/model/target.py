"""A board at a debug probe, as the server sees its core (board debugging, looper-srv#17).

What `looper-srv hardware` says about the chip it is attached to: whether
its core runs, stands or is gone, where it stands, and -- while it stands in
a fault handler or is locked up -- the fault, decoded. Every text is the
server's; a HIL test checks them, it does not work them out::

    assert board.target().fault is None, board.target().fault.title
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FaultBit:
    """One bit set in a fault status register.

    Attributes:
        register: The register it is in, ``CFSR.BFSR`` or ``HFSR``.
        name: The bit, ``PRECISERR``.
        text: What it means, ``Precise data bus error: BFAR holds the address.``
    """

    register: str
    name: str
    text: str


@dataclass(frozen=True)
class BoardFault:
    """A fault the core stands in, decoded by the server (BD3).

    Not `looper.Fault`, which is a fault a chain scenario injects into a
    simulation; this one happened on a board.

    Attributes:
        kind: ``hard``, ``mem_manage``, ``bus``, ``usage``, ``secure`` or ``lockup``.
        title: ``HardFault, escalated from a BusFault: precise data bus error``.
        short: The header's chip, ``HardFault · PRECISERR``.
        bits: Every bit set, in register order.
        stacked_place: The line of the stacked PC, ``(path, line)``; None
            where it is not known.
        stacked_pc_text: ``0x08000412 main.c:88 (stacked PC)``, or why it is
            not certain.
        stacked_lr_text: ``0x080003c9 app.c:41 (stacked LR)``.
        fault_address: The address in MMFAR or BFAR when it is valid; 0 otherwise.
        fault_address_text: ``0x20005040 · app.buffer + 64 (just past its
            end)``; empty when the address is not valid.
        advice: What to look at next.
        imprecise: Whether the bus error was imprecise, so that the stacked
            PC lies after the store that failed.
    """

    kind: str
    title: str
    short: str = ""
    bits: tuple[FaultBit, ...] = ()
    stacked_place: tuple[str, int] | None = None
    stacked_pc_text: str = ""
    stacked_lr_text: str = ""
    fault_address: int = 0
    fault_address_text: str = ""
    advice: str = ""
    imprecise: bool = False

    def bit(self, name: str) -> FaultBit:
        """The bit of that name, ``fault.bit("PRECISERR")``.

        Raises:
            KeyError: If no bit of that name is set.
        """
        found = next((one for one in self.bits if one.name == name), None)
        if found is None:
            raise KeyError(f"{name} is not set; set are {[one.name for one in self.bits]}")
        return found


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
        fault: The fault the core stands in, decoded; None while it runs or
            stands elsewhere, and from a server without fault analysis.
    """

    chip: str
    core_state: str
    pc_text: str = ""
    halt_reason_text: str = ""
    problem_text: str = ""
    probe_text: str = ""
    halted_at: tuple[str, int] | None = None
    fault: BoardFault | None = None
