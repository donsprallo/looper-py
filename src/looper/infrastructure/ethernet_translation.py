"""The head of an Ethernet frame, between the contract and the domain (looper-srv#41)."""

from __future__ import annotations

from looper.domain.model.ethernet import EthernetHead, EthernetLoss
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: Why nobody took a frame, by the contract's number; NONE is missing and becomes None.
LOSSES = {
    contract.ETHERNET_LOSS_LINK_DOWN: EthernetLoss.LINK_DOWN,
    contract.ETHERNET_LOSS_BUFFER_TOO_SHORT: EthernetLoss.BUFFER_TOO_SHORT,
    contract.ETHERNET_LOSS_QUEUE_FULL: EthernetLoss.QUEUE_FULL,
}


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
        data_offset=detail.data_offset,
        destination_text=detail.destination_text,
        loss=LOSSES.get(detail.loss),
    )
