"""Which modules of the architecture a run used, by the calls of their public functions.

A module can be linked and never used, because something beside it does its
work. The counting build counts what ran, calls through function pointers
too; every sentence about it is the server's (looper-srv#54).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class ModuleState(StrEnum):
    """What the counts say about one module."""

    #: At least one of its public functions ran.
    USED = "used"
    #: It has public functions, and none ran.
    NEVER_RAN = "never_ran"
    #: The build counted none of its public functions: nothing is known.
    NOT_COUNTED = "not_counted"
    #: Types, macros or data alone: there is nothing that could run.
    NOTHING_PUBLIC = "nothing_public"


@dataclass(frozen=True)
class FunctionUsage:
    """One public function of a module.

    Attributes:
        name: Its name.
        path: The file it lies in.
        line: Where it begins.
        is_counted: Whether the build counted it.
        calls: How often it ran, whoever called it; 0 when it was not counted.
        calls_text: The same in words, ``1 204 calls``, ``never called``.
    """

    name: str
    path: str = ""
    line: int = 0
    is_counted: bool = False
    calls: int = 0
    calls_text: str = ""


@dataclass(frozen=True)
class ModuleUsage:
    """One module, and how much of it ran.

    Attributes:
        name: Its path from the source root.
        layer: Its layer; empty when it is in none.
        state: Whether it was used, or why that is not known.
        state_text: ``2 of 3 public functions ran, 1 204 calls``.
        public_functions: How many public functions it has.
        functions_run: How many of them ran.
        calls: The calls of all of them.
        functions: Its public functions, the one called most first.
    """

    name: str
    layer: str = ""
    state: ModuleState = ModuleState.NOT_COUNTED
    state_text: str = ""
    public_functions: int = 0
    functions_run: int = 0
    calls: int = 0
    functions: tuple[FunctionUsage, ...] = ()


@dataclass(frozen=True)
class RunUsage:
    """The modules asked for, and whether the run used any of them.

    Attributes:
        used: Whether a public function of any of them ran.
        is_counting: Whether this build counts at all; `note` says how to get
            one that does.
        modules: The modules, those that never ran first.
        summary_text: ``1 of 4 modules never ran a public function``.
        since_us: Where the counts begin, in simulated microseconds.
        at_us: Where they end: the moment of the question.
        is_complete: Whether every file was read; modules may be missing before.
        note: Why there is nothing, or not everything; empty otherwise.
    """

    used: bool = False
    is_counting: bool = False
    modules: tuple[ModuleUsage, ...] = ()
    summary_text: str = ""
    since_us: int = 0
    at_us: int = 0
    is_complete: bool = False
    note: str = ""

    @property
    def unused(self) -> tuple[str, ...]:
        """The modules with public functions of which none ran, by name."""
        return tuple(one.name for one in self.modules if one.state is ModuleState.NEVER_RAN)

    def module(self, name: str) -> ModuleUsage:
        """The module of that path.

        Raises:
            KeyError: If it is not among them; the message names those that are.
        """
        for one in self.modules:
            if one.name == name:
                return one
        known = ", ".join(one.name for one in self.modules) or "none"
        raise KeyError(f"no module {name!r}; the modules: {known}")

    @property
    def failure_text(self) -> str:
        """Why these modules do not count as used, in the server's sentences."""
        if not self.is_counting:
            return self.note
        parts = [self.summary_text, *(f"{one.name}: {one.state_text}" for one in self.modules)]
        return "\n  ".join(part for part in (*parts, self.note) if part)
