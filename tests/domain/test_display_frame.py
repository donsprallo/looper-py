"""A display's frame: its pixels by place, the lit ones, and the picture as text (looper-srv#94)."""

from __future__ import annotations

import pytest

from looper import DisplayFrame


def _frame(pixels: bytes) -> DisplayFrame:
    return DisplayFrame(name="oled", sim_us=0, width=4, height=2, depth=1, pixels=pixels)


def test_a_pixel_is_read_by_column_and_row_from_the_top_left() -> None:
    frame = _frame(bytes([1, 1, 0, 0, 0, 0, 1, 1]))

    assert (frame.pixel(0, 0), frame.pixel(3, 0), frame.pixel(3, 1)) == (1, 0, 1)
    assert frame.lit() == ((0, 0), (1, 0), (2, 1), (3, 1))
    assert frame.text() == "##..\n..##"


def test_pixels_that_do_not_fill_the_picture_and_a_place_outside_it_are_refused() -> None:
    with pytest.raises(ValueError, match="has 8 pixels, not 3"):
        _frame(bytes(3))
    with pytest.raises(IndexError, match="outside the 4 x 2 display"):
        _frame(bytes(8)).pixel(4, 0)
