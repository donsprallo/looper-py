"""The firmware's size on the target, from its cross ELF and linker map (looper-srv#12).

A simulation runs the firmware built for this PC; how much flash and RAM
the build for the microcontroller takes is read by the server from the
cross ELF ``[target] elf`` names, measured against the regions of its map
(``[target] map``) or of ``[target.regions]``, and against the budgets of
``[target] budget``. Every sentence here is the server's.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

#: Where a region stands: no budget, within it, in its last twentieth, over it, over the region.
BudgetState = Literal["none", "ok", "near", "over", "full"]
#: What a section holds.
SectionKind = Literal["other", "text", "rodata", "data", "bss", "stack_heap"]


@dataclass(frozen=True)
class Region:
    """A memory region of the target and how much of it the build uses.

    Attributes:
        name: Its name, such as ``FLASH``.
        origin: Where it begins.
        length: How many bytes it holds.
        used: How many of them the build uses.
        used_text: ``23.4 kB of 64 kB``.
        share_permille: The share used, in thousandths.
        budget_permille: The share allowed, in thousandths; 0 without a budget.
        state: Where it stands against the budget and the region.
        state_text: ``within the budget of 90 %``, ``over the budget of 80 % by 1.2 kB``.
    """

    name: str
    origin: int
    length: int
    used: int
    used_text: str = ""
    share_permille: int = 0
    budget_permille: int = 0
    state: BudgetState = "none"
    state_text: str = ""

    @property
    def is_within_budget(self) -> bool:
        """Whether the build fits the region and, where there is one, its budget."""
        return self.state not in ("over", "full")


@dataclass(frozen=True)
class Section:
    """A section of the image: where it runs and where it is stored."""

    name: str
    kind: SectionKind
    region: str
    load_region: str
    address: int
    size: int
    size_text: str = ""


@dataclass(frozen=True)
class FootprintFile:
    """What one file (``main.o``, ``libc.a(memcpy.o)``, ``src/main.c``) puts into the image."""

    path: str
    display_path: str
    flash_bytes: int
    ram_bytes: int
    text: int = 0
    rodata: int = 0
    data: int = 0
    bss: int = 0


@dataclass(frozen=True)
class FootprintSymbol:
    """A function or variable of the image, with the file that placed it."""

    name: str
    file: str
    section: str
    kind: SectionKind
    address: int
    size: int
    region: str = ""


@dataclass(frozen=True)
class Footprint:
    """The firmware's size on the target, or why there is none.

    Attributes:
        available: Whether the cross ELF could be read.
        unavailable_text: Why not, with what to do; empty when it could.
        elf_path: The cross ELF, as the server found it.
        elf_text: ``build/arm/blinky.elf · built 10:42``.
        source_text: Where the regions come from, or that there are none.
        regions: The regions with how much of each the build uses.
        sections: The sections, by address.
        files: The files, the most flash first.
        symbols: The largest symbols, at most 500.
        summary_text: ``FLASH 23.4 kB of 64 kB (37 %) · RAM 5.1 kB of 20 kB (26 %)``.
        stack_worst_case_bytes: The stack's worst case from the ``.su`` files; 0 unknown.
        stack_text: The worst case and the RAM left after it.
    """

    available: bool
    unavailable_text: str = ""
    elf_path: str = ""
    elf_text: str = ""
    source_text: str = ""
    regions: tuple[Region, ...] = ()
    sections: tuple[Section, ...] = ()
    files: tuple[FootprintFile, ...] = ()
    symbols: tuple[FootprintSymbol, ...] = ()
    summary_text: str = ""
    stack_worst_case_bytes: int = 0
    stack_text: str = ""

    def region(self, name: str) -> Region:
        """The region of this name, such as ``RAM``.

        Raises:
            KeyError: If the footprint has no such region.
        """
        for region in self.regions:
            if region.name == name:
                return region
        known = ", ".join(region.name for region in self.regions) or "none"
        raise KeyError(f"no region {name!r}; the regions are {known}")
