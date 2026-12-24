"""Displays from the contract's messages into the domain (looper-srv#94)."""

from __future__ import annotations

from typing import Any

from looper.domain.model.displays import DisplayEntry, DisplayFrame


def entries_of(listed: Any) -> tuple[DisplayEntry, ...]:
    """The entries of a ``DisplayList``."""
    return tuple(
        DisplayEntry(
            name=entry.name,
            model=entry.model,
            width=entry.width,
            height=entry.height,
            depth=entry.depth,
            target_text=entry.target_text,
            unavailable_text=entry.unavailable_text,
        )
        for entry in listed.displays
    )


def frame_of(frame: Any) -> DisplayFrame:
    """A ``DisplayFrame`` message as the domain's frame."""
    return DisplayFrame(
        name=frame.name,
        sim_us=frame.sim_us,
        width=frame.width,
        height=frame.height,
        depth=frame.depth,
        pixels=bytes(frame.pixels),
        display_on=frame.display_on,
        contrast=frame.contrast,
        inverted=frame.inverted,
        entire_on=frame.entire_on,
        frames_written=frame.frames_written,
        rows_per_byte=frame.rows_per_byte,
    )
