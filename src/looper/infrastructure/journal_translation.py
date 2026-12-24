"""One kind of event of the stream, between the contract and the domain."""

from __future__ import annotations

from looper.domain.model.journal import JournalPage, JournalSelection
from looper.infrastructure import call_site_translation, translation
from looper.infrastructure.contract import looper_inspector_pb2 as contract

#: The contract's kind of event for each kind a test can read.
KINDS = {
    "pins": contract.EVENT_KIND_PIN,
}


def filter_of(selection: JournalSelection) -> contract.EventFilter:
    """The server's filter for a selection."""
    return contract.EventFilter(kinds=[KINDS[selection.kind]], pin_ids=selection.pin_ids)


def page_of(message: contract.EventBatch) -> JournalPage:
    """One page of the selected events."""
    return JournalPage(
        pin_changes=call_site_translation.pin_changes_of(message),
        next_event_seq=message.next_event_seq,
        sim_now_us=message.sim_now_us,
        lost=translation.loss_of(message.lost),
        epoch_changed=message.epoch_changed,
    )
