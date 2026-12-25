"""The packages a project takes components, models and profiles from, as the server lists them.

What they are is what the *next* build would use; the simulation that runs
keeps what it was built with. Every text is the server's.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass


@dataclass(frozen=True)
class Package:
    """One package.

    Attributes:
        name: As looper.toml or another package names it.
        version: ``0.3.0``, ``local`` for a folder beside the project, the
            short commit when one is pinned, or ``not resolved``.
        commit: The whole commit; empty for a local package.
        origin: Where its files are, ``cache of this computer``.
        place: Where it comes from, ``github.com/donsprallo/looper-chips``.
        address: That in full, a repository's address or a path.
        folder: The folder of its files on the server's computer; empty while
            they are not there.
        provides_text: What it offers, ``12 components, 1 profile``.
        provides_detail_text: The same by name, one line per kind.
        asked_text: What looper.toml asks for, ``asked for 0.3.0``.
        brought_by_text: Which package needs it; empty for one the project names.
        is_direct: Whether looper.toml names it itself.
        problem: Why the next build could not use it; empty when it can.
    """

    name: str
    version: str = ""
    commit: str = ""
    origin: str = ""
    place: str = ""
    address: str = ""
    folder: str = ""
    provides_text: str = ""
    provides_detail_text: str = ""
    asked_text: str = ""
    brought_by_text: str = ""
    is_direct: bool = False
    problem: str = ""


@dataclass(frozen=True)
class Packages:
    """Every package of the project, in the order a build looks a name up.

    Attributes:
        state: ``fits`` when the next build finds them all, ``none`` for a
            project without packages; else ``lock_missing``, ``lock_stale``,
            ``lock_unreadable``, ``not_fetched``, ``changed`` or ``unusable``.
        problem: The first thing the next build would stop at; empty when
            nothing is wrong.
        more_problems: How many more there are.
        command: What to type to end it, in the folder of looper.toml:
            ``looper-srv deps update``; empty where no command helps.
        packages: The packages.
        empty_text: What the server says when there are none.
    """

    state: str = "none"
    problem: str = ""
    more_problems: int = 0
    command: str = ""
    packages: tuple[Package, ...] = ()
    empty_text: str = ""

    def __iter__(self) -> Iterator[Package]:
        """The packages, in their order."""
        return iter(self.packages)

    def named(self, name: str) -> Package:
        """The package of that name.

        Raises:
            KeyError: If there is none; the message names what there is.
        """
        for one in self.packages:
            if one.name == name:
                return one
        known = ", ".join(one.name for one in self.packages) or self.empty_text or "none"
        raise KeyError(f"no package {name!r}; the packages: {known}")
