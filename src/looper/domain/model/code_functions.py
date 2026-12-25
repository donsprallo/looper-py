"""The project's functions with their measures, as the Architect reads them."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CodeMeasure:
    """One measure of a function.

    Attributes:
        key: ``cognitive``, ``nesting``, ``statements``, ``mccabe`` ...
        value: The number.
        value_text: The number as the server writes it.
        severity: ``good``, ``noticeable`` or ``critical``, by the project's limits.
        limit_text: The limit it is judged by, ``noticeable from 15``; empty without one.
        explanation: What it means and what helps; empty while it is good.
    """

    key: str
    value: float = 0.0
    value_text: str = ""
    severity: str = ""
    limit_text: str = ""
    explanation: str = ""


@dataclass(frozen=True)
class CodeFunction:
    """One function of the project.

    Attributes:
        name: Its name; in C++ with its scope, ``blinky::io::now_ms``, and
            with its parameters when it is overloaded.
        signature: As the code declares it.
        path: The file it lies in.
        first_line: Where it begins.
        last_line: Where it ends.
        module: The module it lies in.
        is_static: Whether only its file sees it.
        severity: The worst of its measures.
        measures: Every measure of it.
    """

    name: str
    signature: str = ""
    path: str = ""
    first_line: int = 0
    last_line: int = 0
    module: str = ""
    is_static: bool = False
    severity: str = ""
    measures: tuple[CodeMeasure, ...] = ()

    def measure(self, key: str) -> CodeMeasure:
        """The measure of that key.

        Raises:
            KeyError: If there is none; the message names what there is.
        """
        for one in self.measures:
            if one.key == key:
                return one
        known = ", ".join(one.key for one in self.measures) or "none"
        raise KeyError(f"no measure {key!r}; the measures: {known}")


@dataclass(frozen=True)
class CodeFunctions:
    """Every function of the project.

    Attributes:
        functions: The functions.
        is_complete: Whether every file was read for this answer.
        note: What the server says beside them.
    """

    functions: tuple[CodeFunction, ...] = ()
    is_complete: bool = False
    note: str = ""

    @property
    def names(self) -> tuple[str, ...]:
        """The functions' names."""
        return tuple(one.name for one in self.functions)

    def function(self, name: str) -> CodeFunction:
        """The function of that name; the first one when two files have it.

        Raises:
            KeyError: If there is none.
        """
        for one in self.functions:
            if one.name == name:
                return one
        raise KeyError(f"no function {name!r} among the {len(self.functions)} of the project")
