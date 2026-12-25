"""Who holds the blocks that are out."""

from __future__ import annotations

import pytest

from looper import HeapSite, HeapUsage


def test_a_function_s_blocks_are_found_by_its_name() -> None:
    push = HeapSite("push", blocks=1, bytes_used=256)

    assert HeapUsage(is_watched=True, outstanding=(HeapSite("log"), push)).site("push") is push


def test_a_function_that_holds_nothing_is_told_who_does() -> None:
    with pytest.raises(KeyError, match="pop holds no block; held by: push"):
        HeapUsage(is_watched=True, outstanding=(HeapSite("push"),)).site("pop")


def test_an_unwatched_allocator_says_how_to_watch_it() -> None:
    with pytest.raises(KeyError, match="track_allocations = true"):
        HeapUsage().site("push")
