"""The head of an Ethernet frame, between the contract and the domain (looper-srv#41)."""

from __future__ import annotations

from looper.domain.model.ethernet import EthernetHead
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def head_of(exchange: contract.Exchange) -> EthernetHead | None:
    """The head of the frame an exchange carried; None on every other bus."""
    if not exchange.HasField("ethernet"):
        return None
    detail = exchange.ethernet
    return EthernetHead(
        destination=bytes(detail.destination),
        source=bytes(detail.source),
        ethertype=detail.ethertype,
        vlan=detail.vlan if detail.HasField("vlan") else None,
    )
