"""The footprint and the watch formats as the contract carries them (looper-srv#10, #12)."""

from __future__ import annotations

from looper.domain.model.footprint import (
    BudgetState,
    Footprint,
    FootprintFile,
    FootprintSymbol,
    Region,
    Section,
    SectionKind,
)
from looper.domain.model.variables import WatchFormat
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: The contract's numbers by format.
FORMAT_NUMBERS = {
    "natural": contract.WATCH_FORMAT_NATURAL,
    "decimal": contract.WATCH_FORMAT_DECIMAL,
    "hex": contract.WATCH_FORMAT_HEX,
    "binary": contract.WATCH_FORMAT_BINARY,
    "char": contract.WATCH_FORMAT_CHAR,
}
#: The formats by the contract's numbers.
FORMATS: dict[int, WatchFormat] = {
    contract.WATCH_FORMAT_NATURAL: "natural",
    contract.WATCH_FORMAT_DECIMAL: "decimal",
    contract.WATCH_FORMAT_HEX: "hex",
    contract.WATCH_FORMAT_BINARY: "binary",
    contract.WATCH_FORMAT_CHAR: "char",
}

_BUDGET_STATES: dict[int, BudgetState] = {
    contract.BUDGET_NONE: "none",
    contract.BUDGET_OK: "ok",
    contract.BUDGET_NEAR: "near",
    contract.BUDGET_OVER: "over",
    contract.BUDGET_FULL: "full",
}
_SECTION_KINDS: dict[int, SectionKind] = {
    contract.SECTION_OTHER: "other",
    contract.SECTION_TEXT: "text",
    contract.SECTION_RODATA: "rodata",
    contract.SECTION_DATA: "data",
    contract.SECTION_BSS: "bss",
    contract.SECTION_STACK_HEAP: "stack_heap",
}


def format_number(format: WatchFormat) -> contract.WatchFormat:  # noqa: A002 - the contract's word
    """The contract's number of a format.

    Raises:
        ValueError: If the format is none of the five.
    """
    if format not in FORMAT_NUMBERS:
        raise ValueError(f"no number format {format!r}; choose one of {', '.join(FORMAT_NUMBERS)}")
    return FORMAT_NUMBERS[format]


def format_of(message: contract.WatchView) -> WatchFormat:
    """The format a watch's `display_value` follows."""
    return FORMATS.get(message.format, "natural")


def offered_formats_of(message: contract.WatchView) -> tuple[WatchFormat, ...]:
    """The formats a watch offers, ``natural`` first."""
    return tuple(FORMATS.get(number, "natural") for number in message.formats)


def footprint_of(message: contract.FootprintView) -> Footprint:
    """The footprint, or why there is none."""
    return Footprint(
        available=message.available,
        unavailable_text=message.unavailable_text,
        elf_path=message.elf_path,
        elf_text=message.elf_text,
        source_text=message.source_text,
        regions=tuple(_region_of(region) for region in message.regions),
        sections=tuple(_section_of(section) for section in message.sections),
        files=tuple(_file_of(file) for file in message.files),
        symbols=tuple(_symbol_of(symbol) for symbol in message.symbols),
        summary_text=message.summary_text,
        stack_worst_case_bytes=message.stack_worst_case_bytes,
        stack_text=message.stack_text,
    )


def _region_of(message: contract.MemoryRegionView) -> Region:
    return Region(
        name=message.name,
        origin=message.origin,
        length=message.length,
        used=message.used,
        used_text=message.used_text,
        share_permille=message.share_permille,
        budget_permille=message.budget_permille,
        state=_BUDGET_STATES.get(message.state, "none"),
        state_text=message.state_text,
    )


def _section_of(message: contract.SectionView) -> Section:
    return Section(
        name=message.name,
        kind=_SECTION_KINDS.get(message.kind, "other"),
        region=message.region,
        load_region=message.load_region,
        address=message.address,
        size=message.size,
        size_text=message.size_text,
    )


def _file_of(message: contract.FootprintFile) -> FootprintFile:
    return FootprintFile(
        path=message.path,
        display_path=message.display_path,
        flash_bytes=message.flash_bytes,
        ram_bytes=message.ram_bytes,
        text=message.text,
        rodata=message.rodata,
        data=message.data,
        bss=message.bss,
    )


def _symbol_of(message: contract.FootprintSymbol) -> FootprintSymbol:
    return FootprintSymbol(
        name=message.name,
        file=message.file,
        section=message.section,
        kind=_SECTION_KINDS.get(message.kind, "other"),
        address=message.address,
        size=message.size,
        region=message.region,
    )
