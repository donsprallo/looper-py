"""Switch networks through the gRPC adapter: view, path, faults and events (stage D)."""

from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import grpc
import pytest

from looper import SimulationRefusedError
from looper.domain.model.switching import (
    ContactForm,
    ContactState,
    SwitchingFault,
    SwitchingFaultKind,
)
from looper.domain.model.switching_marks import SwitchingMarkKind
from looper.infrastructure.contract import looper_inspector_pb2 as contract
from looper.infrastructure.contract import looper_inspector_pb2_grpc as service
from looper.infrastructure.grpc_inspector import GrpcInspector


def _network() -> contract.SwitchNetworkView:
    """SW1 with K12 welded, IN3 joined to OUT4, and the broken rule of the matrix."""
    contact = contract.ContactView(
        contact=1,
        form=contract.CONTACT_FORM_NO,
        nets=["IN3", "OUT4"],
        state=contract.CONTACT_STATE_CLOSED,
        since_us=0,
        state_text="closed since 0 s",
    )
    k12 = contract.SwitchElementView(
        reference="K12",
        kind_text="Signal relay",
        contacts=[contact],
        fault=contract.SWITCHING_FAULT_STUCK_CLOSED,
        fault_text="Stuck closed · Contact welded",
        chain_text="EXP1_GPB3 → U5 ch 4 → K12.1",
        operations=2,
    )
    finding = contract.SwitchingFinding(
        kind=contract.SWITCHING_FINDING_RULE, text="Source and return: IN1 and IN2 connected"
    )
    return contract.SwitchNetworkView(
        name="SW1",
        rows=["IN1"],
        columns=["OUT4"],
        elements=[k12],
        groups=[contract.NetGroup(group_id=4, nets=["IN3", "OUT4"])],
        findings=[finding],
        budget_text="1 on · 0 mA of 500 mA",
        budget_limit_ma=500,
    )


class SwitchingServicer(service.InspectorServicer):  # type: ignore[misc]
    """One network, a path through K12, the faults it takes and one page of events."""

    def __init__(self) -> None:
        self.faults: list[Any] = []
        self.paths: list[Any] = []

    def DescribeSwitching(self, request: Any, context: Any) -> contract.SwitchingView:
        return contract.SwitchingView(networks=[_network()])

    def ObserveSwitching(self, request: Any, context: Any) -> contract.SwitchingView:
        return contract.SwitchingView(networks=[_network()], sim_us=5_000)

    def QuerySwitchingPath(self, request: Any, context: Any) -> contract.SwitchingPathView:
        self.paths.append(request)
        return contract.SwitchingPathView(
            connected=True, text="IN3 → K12.1 → OUT4", through=["K12"]
        )

    def SetSwitchingFault(self, request: Any, context: Any) -> contract.Ack:
        self.faults.append(request)
        if request.element == "K99":
            return contract.Ack(
                refusal=contract.REFUSAL_UNKNOWN_TARGET, refusal_text="SW1 has no element K99."
            )
        return contract.Ack(command_seq=1)

    def ReadEvents(self, request: Any, context: Any) -> contract.EventBatch:
        bounce = contract.SwitchingEvent(
            network="SW1",
            kind=contract.SwitchingEvent.CONTACT,
            element="K1",
            contact=1,
            contact_state=contract.CONTACT_STATE_BOUNCING,
            bounce=True,
            text="K1.1 opened: IN1–OUT1 (bounce)",
        )
        alone = contract.SwitchingEvent(
            network="SW1",
            kind=contract.SwitchingEvent.GROUP,
            group=contract.NetGroup(nets=["OUT1"]),
            text="OUT1 stands alone",
        )
        events = [
            contract.Event(event_seq=3, sim_us=13_300, switching=bounce),
            contract.Event(event_seq=4, sim_us=13_300, switching=alone),
        ]
        return contract.EventBatch(events=events, next_event_seq=5, sim_now_us=20_000)


@pytest.fixture
def servicer() -> SwitchingServicer:
    return SwitchingServicer()


@pytest.fixture
def inspector(servicer: SwitchingServicer) -> Iterator[GrpcInspector]:
    """An adapter connected to the scripted server on a free port."""
    server = grpc.server(ThreadPoolExecutor(max_workers=1))
    service.add_InspectorServicer_to_server(servicer, server)
    port = server.add_insecure_port("127.0.0.1:0")
    server.start()
    connected = GrpcInspector(f"127.0.0.1:{port}")
    yield connected
    connected.close()
    server.stop(None)


def test_a_network_comes_with_its_elements_contacts_groups_and_findings(
    inspector: GrpcInspector,
) -> None:
    state = inspector.observe_switching()

    network = state.network("SW1")
    k12 = network.element("K12")
    (contact,) = k12.contacts
    assert state.sim_us == 5_000 and network.budget_text.startswith("1 on")
    assert (k12.fault, k12.fault_text) == (
        SwitchingFaultKind.STUCK_CLOSED,
        "Stuck closed · Contact welded",
    )
    assert (contact.form, contact.state, contact.nets) == (
        ContactForm.NO,
        ContactState.CLOSED,
        ("IN3", "OUT4"),
    )
    assert network.groups[0].nets == ("IN3", "OUT4")
    assert network.findings[0].kind == "rule"


def test_a_path_is_asked_of_one_network(
    inspector: GrpcInspector, servicer: SwitchingServicer
) -> None:
    path = inspector.query_switching_path("SW1", "IN3", "OUT4")

    asked = servicer.paths[0]
    assert (asked.network, asked.from_net, asked.to_net) == ("SW1", "IN3", "OUT4")
    assert path.connected and path.through == ("K12",)


def test_a_fault_goes_out_with_its_time_and_a_refusal_is_the_server_s(
    inspector: GrpcInspector, servicer: SwitchingServicer
) -> None:
    welded = SwitchingFault("SW1", SwitchingFaultKind.STUCK_CLOSED, element="K12", contact=1)
    dead = SwitchingFault(
        "SW1", SwitchingFaultKind.CONTROL_DEAD, stage="U7 ch 5", at_us=2_000, until_restart=True
    )

    inspector.set_switching_fault(welded)
    inspector.set_switching_fault(dead)
    with pytest.raises(SimulationRefusedError, match="SW1 has no element K99"):
        inspector.set_switching_fault(SwitchingFault("SW1", SwitchingFaultKind.STUCK_OPEN, "K99"))

    now, later, _ = servicer.faults
    assert (now.element, now.contact, now.kind, now.set) == (
        "K12",
        1,
        contract.SWITCHING_FAULT_STUCK_CLOSED,
        True,
    )
    assert not now.HasField("at_us")
    assert (later.stage, later.at_us, later.until_restart) == ("U7 ch 5", 2_000, True)


def test_the_events_of_a_page_are_switching_marks_with_their_time(inspector: GrpcInspector) -> None:
    page = inspector.read_events(0, 0)

    bounce, alone = page.switching_marks
    assert (bounce.kind, bounce.contact_state, bounce.bounce) == (
        SwitchingMarkKind.CONTACT,
        ContactState.BOUNCING,
        True,
    )
    assert (alone.sim_us, alone.event_seq, alone.group) is not None
    assert alone.group is not None and alone.group.nets == ("OUT1",)
    assert (alone.sim_us, alone.event_seq) == (13_300, 4)
