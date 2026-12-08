"""What the files say of the board beyond its parts (device page stage 2).

Where the board was read from -- a simulation, or the files alone in a
project's code and at a probe --, where a file declares a part, and the
components no device uses, each with the ``[[devices]]`` entry the server
offers to copy. Every text is the server's.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class BoardSource(StrEnum):
    """What the board's parts come from."""

    #: The files and what the board code registered in a simulation.
    RUNTIME = "runtime"
    #: The files alone: looper.toml, component.toml, contract.toml.
    FILES = "files"


@dataclass(frozen=True)
class DefinitionPlace:
    """Where looper.toml or the contract declares a part.

    Attributes:
        path: The file, as the server names it.
        line: The line of the part's table, from 1.
    """

    path: str
    line: int


@dataclass(frozen=True)
class UnusedComponent:
    """A component on ``[components] paths`` that no device of ``[[devices]]`` uses.

    Attributes:
        component: Its name, ``flash``.
        text: ``flash is used by no device.``
        toml_text: A ``[[devices]]`` entry to copy, its bus and lines left to fill.
    """

    component: str
    text: str = ""
    toml_text: str = ""
