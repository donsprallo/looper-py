"""Bus decoders and the signals they give, between the contract and the domain (looper-srv#42)."""

from __future__ import annotations

from looper.domain.model.bus_decoders import BusDecoder, BusSignal, DecoderRequest, DecoderState
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: The contract's word for each direction; None is both ways.
DIRECTIONS = {
    "outbound": contract.BUS_DECODER_DIRECTION_SENT,
    "inbound": contract.BUS_DECODER_DIRECTION_RECEIVED,
    None: contract.BUS_DECODER_DIRECTION_BOTH,
}
DIRECTION_WORDS = {number: word for word, number in DIRECTIONS.items()}

STATES = {
    contract.BUS_DECODER_STATE_DECODES: DecoderState.DECODES,
    contract.BUS_DECODER_STATE_FAILED: DecoderState.FAILED,
    contract.BUS_DECODER_STATE_FILE_CHANGED: DecoderState.FILE_CHANGED,
}


def add_request_of(request: DecoderRequest) -> contract.AddBusDecoderRequest:
    """A DBC for a bus, as the contract carries it."""
    return contract.AddBusDecoderRequest(
        bus_id=request.bus_id,
        path=request.path,
        direction=DIRECTIONS[request.direction],
        messages=request.messages,
        prefix=request.prefix,
        replaces_decoder_id=request.replaces_decoder_id,
    )


def decoder_of(view: contract.BusDecoderView) -> BusDecoder:
    """A decoder and what it read so far."""
    return BusDecoder(
        decoder_id=view.decoder_id,
        bus_id=view.bus_id,
        path=view.path,
        text=view.text,
        state=STATES.get(view.state, DecoderState.UNKNOWN),
        channel_ids=tuple(view.channel_ids),
        direction=DIRECTION_WORDS.get(view.direction, "outbound"),
        prefix=view.prefix,
        messages=tuple(view.messages),
        from_definition=view.from_definition,
        decoded_frames=view.decoded_frames,
        unknown_frames=view.unknown_frames,
        short_frames=view.short_frames,
    )


def signal_of(channel: contract.ChannelView) -> BusSignal | None:
    """The signal a channel is decoded from; None for a channel of the firmware."""
    if not channel.HasField("bus_signal"):
        return None
    source = channel.bus_signal
    return BusSignal(
        decoder_id=source.decoder_id,
        bus_id=source.bus_id,
        message_name=source.message_name,
        signal_name=source.signal_name,
        address=source.address,
        extended=source.extended,
        minimum=source.minimum if source.HasField("minimum") else None,
        maximum=source.maximum if source.HasField("maximum") else None,
        multiplex_text=source.multiplex_text,
        decimals=source.decimals if source.HasField("decimals") else None,
    )
