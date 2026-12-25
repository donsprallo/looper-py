"""One kind of event of the stream, between the contract and the domain."""

from __future__ import annotations

from looper.domain.model.journal import FirmwareCall, JournalPage, JournalSelection
from looper.infrastructure import call_site_translation, task_translation, translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: The contract's kind of event for each kind a test can read.
KINDS = {
    "pins": contract.EVENT_KIND_PIN,
    "calls": contract.EVENT_KIND_CALL,
    "task switches": contract.EVENT_KIND_TASK,
    "frames": contract.EVENT_KIND_EXCHANGE,
}


def filter_of(selection: JournalSelection) -> contract.EventFilter:
    """The server's filter for a selection."""
    return contract.EventFilter(
        kinds=[KINDS[selection.kind]],
        pin_ids=selection.pin_ids,
        call_functions=selection.functions,
        bus_ids=selection.bus_ids,
        bus_addresses=selection.bus_addresses,
    )


def page_of(message: contract.EventBatch) -> JournalPage:
    """One page of the selected events."""
    return JournalPage(
        pin_changes=call_site_translation.pin_changes_of(message),
        calls=tuple(_call_of(one) for one in message.events if one.HasField("call")),
        task_switches=task_translation.switches_of(message),
        frames=translation.exchanges_of(message),
        next_event_seq=message.next_event_seq,
        sim_now_us=message.sim_now_us,
        lost=translation.loss_of(message.lost),
        epoch_changed=message.epoch_changed,
    )


def _call_of(event: contract.Event) -> FirmwareCall:
    return FirmwareCall(
        function=event.call.function,
        peripheral=event.call.peripheral,
        sim_us=event.sim_us,
        call_site=event.call.call_site,
        event_seq=event.event_seq,
    )
