"""Pin changes and call sites, from the contract into the domain."""

from __future__ import annotations

from looper.domain.model.call_sites import CallSite, PinChange
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: Who changed a pin, by the contract's number.
SOURCES = {
    contract.SOURCE_FIRMWARE: "firmware",
    contract.SOURCE_CLIENT: "client",
    contract.SOURCE_JOB: "job",
    contract.SOURCE_RULE: "rule",
    contract.SOURCE_COMPONENT: "component",
    contract.SOURCE_CHAIN: "chain",
    contract.SOURCE_GRAPH: "graph",
    contract.SOURCE_LINK: "link",
    contract.SOURCE_HOST: "host",
}


def pin_changes_of(batch: contract.EventBatch) -> tuple[PinChange, ...]:
    """The pins that changed level on one page of the stream."""
    return tuple(
        PinChange(
            pin_id=event.pin.pin_id,
            sim_us=event.sim_us,
            high=event.pin.high,
            source=SOURCES.get(event.pin.source, ""),
            call_site=event.pin.call_site,
            event_seq=event.event_seq,
            sender_device=event.pin.sender_device,
            late_us=event.pin.late_us,
        )
        for event in batch.events
        if event.HasField("pin")
    )


def call_sites_of(message: contract.CallSiteList) -> tuple[CallSite, ...]:
    """The lines the server named."""
    return tuple(
        CallSite(
            call_site=site.call_site,
            path=site.path,
            line=site.line,
            function=site.function,
            place_text=site.place_text,
        )
        for site in message.sites
    )
