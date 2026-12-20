"""The accesses to a simulated chip's registers, between the contract and the domain (stage F)."""

from __future__ import annotations

from looper.application.chip_register_port import HistoryWindow
from looper.domain.model.register_history import CausedStep, RegisterAccess, RegisterHistory
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def history_request_of(window: HistoryWindow) -> contract.RegisterHistoryRequest:
    """The registers, the stretch and how many of its accesses to ask for."""
    return contract.RegisterHistoryRequest(
        register_ids=list(window.register_ids),
        from_us=window.from_us,
        to_us=window.to_us,
        writes_only=window.writes_only,
        most=window.most,
    )


def history_of(message: contract.RegisterHistory) -> RegisterHistory:
    """The accesses newest first, with how many the stretch holds and the server's sentences."""
    return RegisterHistory(
        accesses=tuple(_access_of(one) for one in message.accesses),
        total=message.total,
        summary_text=message.summary_text,
        empty_text=message.empty_text,
    )


def _access_of(message: contract.RegisterAccessAt) -> RegisterAccess:
    return RegisterAccess(
        sim_us=message.sim_us,
        register_id=message.register_id,
        value=message.value,
        write=message.write,
        call_site=message.call_site,
        event_seq=message.event_seq,
        text=message.text,
        poked=message.poked,
        change_text=message.change_text,
        transfer_text=message.transfer_text,
        caused=tuple(_step_of(one) for one in message.caused),
    )


def _step_of(message: contract.CausedStep) -> CausedStep:
    return CausedStep(
        sim_us=message.sim_us,
        text=message.text,
        pin_id=message.pin_id if message.HasField("pin_id") else None,
        network=message.network,
        element=message.element,
    )
