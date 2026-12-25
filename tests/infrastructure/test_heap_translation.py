"""The heap's sites, from the contract into the domain."""

from __future__ import annotations

from looper import HeapSite
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.translation import memory_of


def test_the_sites_come_from_the_contract() -> None:
    site = contract.AllocationSiteView(
        function="push",
        origin="firmware",
        file_name="history.hpp",
        blocks=1,
        bytes_used=256,
        size_text="256 B",
    )
    view = contract.MemoryView(heap=contract.HeapUsageView(is_watched=True, outstanding=[site]))

    assert memory_of(view).heap.outstanding == (
        HeapSite("push", 1, 256, "256 B", "firmware", "history.hpp"),
    )
