"""RTT on a board, turned into the values of the domain and back (BD5)."""

from __future__ import annotations

from looper.domain.model.rtt import RttBlock, RttBytes, RttChannelInfo
from looper.infrastructure.contract import looper_inspector_pb2 as contract

DIRECTIONS = {contract.RTT_UP: "up", contract.RTT_DOWN: "down"}


def rtt_bytes_of(message: contract.EventBatch) -> tuple[RttBytes, ...]:
    """The RTT events of a page, in the order of the stream."""
    return tuple(
        RttBytes(
            event_seq=one.event_seq,
            channel=one.rtt.channel,
            direction=DIRECTIONS[one.rtt.direction],
            data=bytes(one.rtt.data),
            at_us=one.sim_us,
        )
        for one in message.events
        if one.HasField("rtt")
    )


def rtt_block_of(message: contract.RttView) -> RttBlock:
    """The control block and its channels, or the server's sentence why there is none."""
    return RttBlock(
        text=message.text,
        found=message.found,
        channels=tuple(
            RttChannelInfo(
                channel=one.channel,
                direction=DIRECTIONS[one.direction],
                name=one.name,
                size=one.size,
                mode_text=one.mode_text,
                moved_bytes=one.bytes,
                text=one.text,
                short_text=one.short_text,
                no_down_text=one.no_down_text,
            )
            for one in message.channels
        ),
    )


def rtt_write_of(channel: int, data: bytes) -> contract.RttWrite:
    """Bytes for a down channel."""
    return contract.RttWrite(channel=channel, data=data)
