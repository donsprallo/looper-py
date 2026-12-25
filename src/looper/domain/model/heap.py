"""What passed through the firmware's allocator, and who holds what is still out (free)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HeapSite:
    """The blocks one function allocated and nobody gave back yet.

    Attributes:
        function: The function that allocated them, as the server names it:
            ``blinky::History<double, 32>::push(double)``.
        blocks: How many are out now.
        bytes_used: Their size together.
        size_text: The size in the server's words, ``256 B``.
        origin: Whose code it is, ``firmware``, ``device model`` or ``library``;
            the blocks the C runtime took before ``main`` are ``library``.
        file_name: The file it lies in; empty when the build does not name it.
    """

    function: str
    blocks: int = 0
    bytes_used: int = 0
    size_text: str = ""
    origin: str = ""
    file_name: str = ""


@dataclass(frozen=True)
class HeapUsage:
    """What passed through the allocator.

    Attributes:
        allocations: Calls that returned a block.
        frees: Blocks given back.
        live_bytes: What is out now.
        peak_bytes: The most that was ever out at once.
        is_watched: Whether the allocator is wrapped in this build.
        outstanding: Who allocated what is out now.
    """

    allocations: int = 0
    frees: int = 0
    live_bytes: int = 0
    peak_bytes: int = 0
    is_watched: bool = False
    outstanding: tuple[HeapSite, ...] = ()

    def site(self, function: str) -> HeapSite:
        """The blocks that function allocated and that are still out.

        Raises:
            KeyError: If it holds none; the message names who does.
        """
        for one in self.outstanding:
            if one.function == function:
                return one
        raise KeyError(f"{function} holds no block; {self._holders()}")

    def _holders(self) -> str:
        """Who holds blocks, for the message of a lookup that found none."""
        if not self.is_watched:
            return "the allocator is not watched, build with track_allocations = true"
        return f"held by: {', '.join(one.function for one in self.outstanding) or 'nobody'}"
