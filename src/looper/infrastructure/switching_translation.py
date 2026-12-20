"""Switch networks between the contract and the domain (stage D).

The contract's enums are numbers with prefixes (``SWITCHING_FAULT_STUCK_CLOSED``,
``CONTACT_STATE_BOUNCING``); the domain names them without, so a test writes
``"STUCK_CLOSED"``.
"""

from __future__ import annotations

from looper.domain.model.switching import (
    Contact,
    ContactForm,
    ContactState,
    NetGroup,
    SwitchElement,
    SwitchingFault,
    SwitchingFaultKind,
    SwitchingFinding,
    SwitchingPath,
    SwitchingState,
    SwitchNetwork,
)
from looper.domain.model.switching_marks import SwitchingMark, SwitchingMarkKind
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def fault_kind_of(number: int) -> SwitchingFaultKind:
    """A fault kind of the contract in the domain's words."""
    name = contract.SwitchingFaultKind.Name(number)
    return SwitchingFaultKind(name.removeprefix("SWITCHING_FAULT_"))


def contact_state_of(number: int) -> ContactState:
    """Where a contact stands, in the domain's words."""
    name = contract.ContactState.Name(number)
    return ContactState(name.removeprefix("CONTACT_STATE_"))


def contact_form_of(number: int) -> ContactForm:
    """A contact's form, in the domain's words."""
    name = contract.ContactForm.Name(number)
    return ContactForm(name.removeprefix("CONTACT_FORM_"))


def mark_kind_of(number: int) -> SwitchingMarkKind:
    """What a switching event is about, in the domain's words."""
    name = contract.SwitchingEvent.Kind.Name(number)
    return SwitchingMarkKind(name.removeprefix("KIND_"))


def state_of(message: contract.SwitchingView) -> SwitchingState:
    """Every network of the view, with the server's sentence when there are none."""
    return SwitchingState(
        networks=tuple(network_of(one) for one in message.networks),
        empty_text=message.empty_text,
        sim_us=message.sim_us,
    )


def network_of(message: contract.SwitchNetworkView) -> SwitchNetwork:
    """One network with its elements, groups, findings and budget."""
    return SwitchNetwork(
        name=message.name,
        summary_text=message.summary_text,
        rows=tuple(message.rows),
        columns=tuple(message.columns),
        elements=tuple(element_of(one) for one in message.elements),
        groups=tuple(group_of(one) for one in message.groups),
        findings=tuple(finding_of(one) for one in message.findings),
        budget_text=message.budget_text,
        budget_ma=message.budget_ma,
        budget_limit_ma=message.budget_limit_ma,
        not_mapped=tuple(element_of(one) for one in message.not_mapped),
    )


def element_of(message: contract.SwitchElementView) -> SwitchElement:
    """One element with its contacts and its fault."""
    return SwitchElement(
        reference=message.reference,
        kind_text=message.kind_text,
        commanded=message.commanded,
        control_current=message.control_current,
        contacts=tuple(contact_of(one) for one in message.contacts),
        fault=fault_kind_of(message.fault),
        fault_text=message.fault_text,
        chain_text=message.chain_text,
        described_in_text=message.described_in_text,
        timing_text=message.timing_text,
        operations=message.operations,
    )


def contact_of(message: contract.ContactView) -> Contact:
    """One contact, its form and where it stands."""
    return Contact(
        contact=message.contact,
        form=contact_form_of(message.form),
        nets=tuple(message.nets),
        state=contact_state_of(message.state),
        since_us=message.since_us,
        state_text=message.state_text,
    )


def group_of(message: contract.NetGroup) -> NetGroup:
    """Nets connected now."""
    return NetGroup(
        nets=tuple(message.nets),
        group_id=message.group_id,
        driver_text=message.driver_text,
        shorted=message.shorted,
    )


def finding_of(message: contract.SwitchingFinding) -> SwitchingFinding:
    """A rule broken, a short, the budget, or a static finding, as ``rule``, ``short``, ..."""
    kind = contract.SwitchingFindingKind.Name(message.kind)
    return SwitchingFinding(
        kind=kind.removeprefix("SWITCHING_FINDING_").lower(),
        text=message.text,
        at_us=message.at_us,
        rule=message.rule,
        elements=tuple(message.elements),
    )


def path_of(message: contract.SwitchingPathView) -> SwitchingPath:
    """Whether two nets are connected, and through what."""
    return SwitchingPath(
        connected=message.connected, text=message.text, through=tuple(message.through)
    )


def fault_request_of(fault: SwitchingFault) -> contract.SwitchingFault:
    """A fault to set or clear, now when it has no time."""
    request = contract.SwitchingFault(
        network=fault.network,
        element=fault.element,
        stage=fault.stage,
        contact=fault.contact,
        kind=contract.SwitchingFaultKind.Value(f"SWITCHING_FAULT_{fault.kind.value}"),
        set=fault.set,
        until_restart=fault.until_restart,
    )
    if fault.at_us is not None:
        request.at_us = fault.at_us
    return request


def marks_of(message: contract.EventBatch) -> tuple[SwitchingMark, ...]:
    """The switching events of a page, each with its time and number."""
    return tuple(mark_of(one) for one in message.events if one.HasField("switching"))


def mark_of(event: contract.Event) -> SwitchingMark:
    """One switching event."""
    switching = event.switching
    return SwitchingMark(
        sim_us=event.sim_us,
        network=switching.network,
        kind=mark_kind_of(switching.kind),
        text=switching.text,
        element=switching.element,
        contact=switching.contact,
        commanded=switching.commanded,
        contact_state=contact_state_of(switching.contact_state),
        bounce=switching.bounce,
        group=group_of(switching.group) if switching.HasField("group") else None,
        rule=switching.rule,
        budget_ma=switching.budget_ma,
        budget_limit_ma=switching.budget_limit_ma,
        fault=fault_kind_of(switching.fault),
        fault_set=switching.fault_set,
        paused=switching.paused,
        event_seq=event.event_seq,
    )
