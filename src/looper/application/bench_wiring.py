"""A simulation wires one of its pins to another device's pin on a bench (Pro, bench stage 2, L2-3).

A mixin of `Simulation`, so that both files stay readable. A wire runs from
an output to an input after a declared delay; which pins fit, which delay is
allowed and what it costs the bench are the server's to say. This only
names the pins, asks, and waits for both devices to restart into the bench,
as a join of buses does.
"""

from __future__ import annotations

from looper.application.arguments import whole_number
from looper.application.bench_joining import answering, settled_bench
from looper.application.bench_membership import JOIN_TIMEOUT_SECONDS
from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model.bench import (
    BenchPhase,
    BenchState,
    JoinCandidate,
    JoinCandidates,
    JoinKind,
    JoinPorts,
)
from looper.domain.model.bench_wires import JoinPinChoice

#: What a wire join names for a bus: none, a wire joins pins.
NO_BUS = 0


class BenchWiring:
    """The pin wires of one simulation to other devices."""

    _inspector: Inspector

    def wire_candidates(self, pin: str, *, delay_us: int) -> JoinCandidates:
        """The other servers on this PC a wire at this simulation's `pin` could go to.

        Each candidate's `pins` are every pin of it, each with why it does
        not fit (an output for an output, an input for an input, a pin the
        signal graph drives). `speed_text` says what `delay_us` would cost
        the bench before the wire is made.

        Raises:
            ProFeatureLockedError: In the free download.
            SimulationRefusedError: If the firmware has no such pin, the
                signal graph drives it, or there is no bench here.
        """
        return self._wire_listing(self._pin_id(pin), delay_us)

    def wire(
        self,
        pin: str,
        *,
        peer: JoinCandidate,
        peer_pin: str | None = None,
        delay_us: int,
        timeout_s: float = JOIN_TIMEOUT_SECONDS,
    ) -> BenchState:
        """Wire `pin` to `peer_pin` of another server, and wait until both are on one bench.

        ``thermostat.wire("HEAT_REQ", peer=gateway, peer_pin="IGN",
        delay_us=50)``: the gateway's IGN follows the thermostat's HEAT_REQ
        50 µs later. The direction follows the pins: an output of this
        device drives an input of the other, an input of this device follows
        an output of the other. Without `peer_pin` the pin the server
        preselected is taken. `peer` may come from `join_candidates` or
        `wire_candidates`; its pins are asked for again with this delay.

        Raises:
            SimulationRefusedError: If the wire cannot be made or did not go
                through, a delay under the server's least among them; the
                message is the server's sentence.
            TimeoutError: If the bench did not form in time.
        """
        pin_id = self._pin_id(pin)
        listing = self._wire_listing(pin_id, delay_us)
        choice = _chosen_pin(_same_server(listing, peer), peer_pin)
        ports = JoinPorts(JoinKind.PIN, pin_id=pin_id, peer_pin_id=choice.pin_id, delay_us=delay_us)
        answered = self._inspector.join_bus(NO_BUS, peer.instance_id, NO_BUS, ports)
        state = settled_bench(self._inspector, answered, BenchPhase.ON_BENCH, timeout_s)
        answering(self._inspector, timeout_s)
        return state

    def _wire_listing(self, pin_id: int, delay_us: int) -> JoinCandidates:
        """The other servers for a wire at pin `pin_id`, with what `delay_us` costs."""
        ports = JoinPorts(JoinKind.PIN, pin_id=pin_id, delay_us=whole_number("delay_us", delay_us))
        return self._inspector.read_join_candidates(NO_BUS, ports)

    def _pin_id(self, name: str) -> int:
        """The number of the pin the firmware calls `name`.

        Raises:
            SimulationRefusedError: If there is none; the message lists the names there are.
        """
        pins = self._inspector.read_pins()
        for one in pins:
            if one.name == name:
                return one.pin_id
        known = ", ".join(sorted(one.name for one in pins)) or "none at all"
        raise SimulationRefusedError(
            f"the firmware registered no pin named {name!r}; it has {known}"
        )


def _same_server(candidates: JoinCandidates, peer: JoinCandidate) -> JoinCandidate:
    """`peer` as the wire's listing shows it, with its pins.

    Raises:
        SimulationRefusedError: If the server no longer lists it.
    """
    for candidate in candidates.candidates:
        if candidate.instance_id == peer.instance_id:
            return candidate
    raise SimulationRefusedError(f"{peer.firmware_name} is no longer among the other servers")


def _chosen_pin(peer: JoinCandidate, label: str | None) -> JoinPinChoice:
    """The other server's pin to wire: the one of that label, else the preselected one.

    A pin that does not fit is still asked for: the server refuses it with its sentence.
    """
    if label is not None:
        for choice in peer.pins:
            if choice.label == label:
                return choice
    chosen = peer.preselected_pin if label is None else None
    if chosen is None:
        offered = ", ".join(choice.label for choice in peer.pins) or "none"
        reason = peer.reason_text or f"it offers {offered}"
        raise SimulationRefusedError(f"{peer.firmware_name} has no pin to wire here: {reason}")
    return chosen
