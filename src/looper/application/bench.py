"""What a test does with a bench: its devices, one clock for all, and the bench's state.

Each device of a bench keeps a server of its own, and each is a `Simulation`
here. Run control from any one of them acts on the whole bench -- the bench
host lets every device run to the furthest time any client waits for, and
the other servers follow a halt within a quarter of a second -- so the bench
moves its clock through the leader and waits, where it matters, until every
device says it followed.

The devices are the leader's server's word: a device that joins the bench
from its own window (bench stage 2, L2-4) restarts the bench with the next
generation, and the bench here asks the leader again whenever its devices
are asked for, so that it grows with the bench and lets go of a device that
left.
"""

from __future__ import annotations

import time
from collections.abc import Callable, Mapping
from types import TracebackType

from looper.application.ports import SimulationUnreachableError
from looper.application.simulation import Simulation
from looper.domain.model import ClockMode
from looper.domain.model.bench import BenchDevice, BenchPhase, BenchState

#: How long the other servers take at most to follow an order: they look five times a second.
FOLLOW_TIMEOUT_SECONDS = 5.0
#: How long to wait between two looks at a device that has not followed yet.
FOLLOW_POLL_SECONDS = 0.05


class Bench:
    """A running bench of devices with joined buses, as a test sees it.

    Use it as a context manager, or call `close` when done: closing lets go
    of every connection and, for a bench started for the test, stops the
    leader's server, which ends the other servers and the bench host.
    """

    def __init__(
        self,
        members: Mapping[str, Simulation],
        leader: str,
        on_close: Callable[[], None] | None = None,
        attach: Callable[[str], Simulation] | None = None,
    ) -> None:
        """A bench of `members` by their names on it, `leader` among them.

        `attach` connects to the server at an address; with it the bench
        attaches to a device that joins later. Without it the bench keeps
        the members it was given.
        """
        if leader not in members:
            raise ValueError(f"the leader {leader!r} is no member of {sorted(members)}")
        self._members = dict(members)
        self._addresses: dict[str, str] = {}
        self._leader = leader
        self._on_close = on_close
        self._attach = attach
        self._closed = False

    @property
    def member_names(self) -> tuple[str, ...]:
        """The devices' names, the leader first, as the leader's server says them now."""
        return tuple(self.members)

    @property
    def members(self) -> Mapping[str, Simulation]:
        """Every device on the bench now by its name, the leader first.

        Asked of the leader's server each time: a device that joined since
        is attached to, one that left is let go, one whose server moved is
        attached to again. While the bench restarts the members stay those
        seen last.
        """
        self._follow_the_bench()
        ordered = (self._leader, *(name for name in self._members if name != self._leader))
        return {name: self._members[name] for name in ordered}

    @property
    def leader(self) -> Simulation:
        """The device that leads the bench."""
        return self._members[self._leader]

    def member(self, name: str) -> Simulation:
        """The device called `name` on the bench, through its own server.

        Raises:
            KeyError: If no member is called so; the message names those there are.
        """
        members = self.members
        if name not in members:
            raise KeyError(f"no member {name!r} on the bench; it has {list(members)}")
        return members[name]

    def state(self) -> BenchState:
        """The bench as the leader's server sees it: its devices, joined buses and marks.

        Raises:
            ProFeatureLockedError: In the free download.
        """
        return self.leader.bench_state()

    def advance(self, seconds: float) -> None:
        """Run the halted bench for a span of simulated time; every device gets there.

        Raises:
            SimulationRefusedError: If the clock is not halted.
        """
        self.leader.advance(seconds)

    def advance_microseconds(self, microseconds: int) -> None:
        """`advance`, for a span given in whole simulated microseconds."""
        self.leader.advance_microseconds(microseconds)

    def hold(self) -> None:
        """Halt the whole bench, and return once every device's clock is halted.

        Raises:
            SimulationRefusedError: If the server declines.
            TimeoutError: If a device did not follow in time.
        """
        self.leader.hold()
        self._followed(ClockMode.HELD)

    def pace(self, ratio: float = 1.0) -> None:
        """Let the whole bench run by itself at `ratio` times real time.

        Raises:
            ValueError: For a ratio of zero or less.
            SimulationRefusedError: If the server declines the pace.
            TimeoutError: If a device did not follow in time.
        """
        self.leader.pace(ratio)
        self._followed(ClockMode.PACED)

    def _followed(self, mode: ClockMode) -> None:
        """Wait until every device's clock goes as `mode`."""
        deadline = time.monotonic() + FOLLOW_TIMEOUT_SECONDS
        for name, simulation in self.members.items():
            while simulation.clock_mode != mode:
                if time.monotonic() > deadline:
                    raise TimeoutError(f"{name} did not follow the bench to {mode.value}")
                time.sleep(FOLLOW_POLL_SECONDS)

    def _follow_the_bench(self) -> None:
        """Bring the members up to the devices the leader's server lists now."""
        devices = self._devices_now()
        if devices is None:
            return
        listed = {device.name for device in devices}
        for name in [name for name in self._members if name not in listed]:
            self._let_go(name)
        for device in devices:
            self._take_in(device)

    def _devices_now(self) -> tuple[BenchDevice, ...] | None:
        """The leader's devices, or None while the bench is not standing to say them."""
        try:
            state = self.leader.bench_state()
        except SimulationUnreachableError:
            return None
        if state.phase is not BenchPhase.ON_BENCH or not state.devices:
            return None
        return state.devices

    def _take_in(self, device: BenchDevice) -> None:
        """Attach to a device not attached yet, or again when its server moved."""
        if device.name == self._leader or not device.address:
            return
        known = self._addresses.get(device.name)
        if device.name in self._members and known in (None, device.address):
            self._addresses[device.name] = device.address
            return
        if self._attach is None:
            return
        if device.name in self._members:
            self._let_go(device.name)
        self._members[device.name] = self._attach(device.address)
        self._addresses[device.name] = device.address

    def _let_go(self, name: str) -> None:
        """Close the connection to a device that left the bench, or whose server moved."""
        self._addresses.pop(name, None)
        if name == self._leader:
            return
        self._members.pop(name).close()

    def close(self) -> None:
        """Let go of every device and stop a bench that was started for the test."""
        if self._closed:
            return
        self._closed = True
        for simulation in self._members.values():
            simulation.close()
        if self._on_close is not None:
            self._on_close()

    def __enter__(self) -> Bench:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()
