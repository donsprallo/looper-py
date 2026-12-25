"""Breakouts: a UART port, a CAN bus or an Ethernet bus of the simulation opened on the host.

A mixin of `Simulation`, so that both files stay readable. What may be
opened, where the host reaches it and every sentence about it are the
server's; this only names the bus by its label and puts the one `port` a
test gives where the contract wants it, as ``port`` in ``[[breakouts]]`` of
looper.toml does: a COM port's name, a pty's link, a TCP or UDP number.
"""

from __future__ import annotations

from dataclasses import replace

from looper.application.bus_naming import bus_id_named
from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model.breakouts import (
    Breakout,
    BreakoutKind,
    BreakoutKinds,
    BreakoutOverflow,
    BreakoutProtocol,
    BreakoutRequest,
    Breakouts,
)

#: The kinds whose `port` is a number, with what it counts.
NUMBERED_KINDS = {
    BreakoutKind.TCP: "TCP number",
    BreakoutKind.SOCKETCAND: "TCP number",
    BreakoutKind.UDP: "UDP port",
}


class BreakoutAccess:
    """The breakouts of one simulation: listing, opening, changing and closing them."""

    _inspector: Inspector

    def breakout_kinds(self, bus: str, *, uart_port: int = 0) -> BreakoutKinds:
        """What `bus` can be broken out as on the server's computer, available or not and why.

        ``simulation.breakout_kinds("CAN1").kind("socketcand").available``.

        Raises:
            SimulationRefusedError: If there is no such bus, it cannot be
                broken out (SPI, I2C), or the server answers no breakouts
                here; the message is the server's sentence.
        """
        return self._inspector.read_breakout_kinds(bus_id_named(self._inspector, bus), uart_port)

    def breakouts(self) -> Breakouts:
        """Every breakout, open, waiting or failed: ``simulation.breakouts().on("UART1")``.

        Lists those of looper.toml, of the board code and of every client.

        Raises:
            SimulationRefusedError: If the server answers no breakouts here.
        """
        return self._inspector.read_breakouts()

    def open_breakout(
        self,
        bus: str,
        *,
        as_: BreakoutKind | str,
        port: int | str | None = None,
        uart_port: int = 0,
        overflow: BreakoutOverflow | str = BreakoutOverflow.HOLD,
        protocol: BreakoutProtocol | str = BreakoutProtocol.RAW,
        peer: str | None = None,
    ) -> Breakout:
        """Open `bus` on the host, as ``[[breakouts]]`` in looper.toml would.

        `as_` is ``tcp`` or ``pty`` (or ``com`` on Windows) for a UART,
        ``socketcand`` for CAN, or ``tcp``/``pty``/``com`` with
        ``protocol="slcan"`` for CAN as SLCAN (python-can ``slcan`` with
        ``socket://127.0.0.1:<number>``, SavvyCAN, slcand), or ``socketcan``
        on Linux with `port` the interface (``"vcan0"``), or ``udp`` for
        Ethernet, one MAC frame a datagram. `port` is a COM
        port's name (``"COM5"``), a
        pty's link, the TCP number of ``tcp`` and ``socketcand``, or the
        port of ``udp``; left
        out, any free number (socketcand: 29536) or the default link. The
        breakout returned says where the host reaches it: ``number`` for a
        client of ``127.0.0.1``, ``where_text`` and ``instruction_text`` in
        the server's words, ``notice_text`` what it did. It opens at the
        next boundary and lasts until the server ends; a restart keeps it.
        `peer`, for ``udp`` alone, is where the firmware's frames go from the
        start, ``"127.0.0.1:47000"``; without it they go to whoever wrote last.

        Raises:
            SimulationRefusedError: If the server refuses it -- a second one
                on the port, a peer of the board code on it, SPI or I2C, a
                kind this bus or platform does not take; the message is its
                sentence.
            ProFeatureLockedError: For a real COM port in the free download.
            TypeError: If `port` is a name for a kind that takes a number.
        """
        kind = BreakoutKind(as_)
        request = BreakoutRequest(
            bus_id=bus_id_named(self._inspector, bus),
            kind=kind,
            uart_port=uart_port,
            overflow=BreakoutOverflow(overflow),
            protocol=BreakoutProtocol(protocol),
            peer=peer,
        )
        return self._inspector.open_breakout(_placed(request, port))

    def change_breakout(
        self,
        breakout: Breakout | int,
        *,
        port: int | str | None = None,
        overflow: BreakoutOverflow | str | None = None,
        peer: str | None = None,
    ) -> Breakout:
        """Open a breakout again with other settings; it keeps its bus and kind.

        `breakout` is a view or its ``breakout_id``; what is left out stays.
        An empty `peer` sends the frames to whoever wrote last again.

        Raises:
            SimulationRefusedError: If the server refuses it, or there is no
                such breakout.
            TypeError: If `port` is a name for a kind that takes a number.
        """
        current = self._breakout(breakout)
        request = BreakoutRequest(
            bus_id=current.bus_id,
            kind=current.kind,
            uart_port=current.uart_port,
            port=current.port,
            number=current.number,
            link=current.link,
            overflow=current.overflow if overflow is None else BreakoutOverflow(overflow),
            breakout_id=current.breakout_id,
            peer=peer,
        )
        return self._inspector.change_breakout(_placed(request, port))

    def close_breakout(self, breakout: Breakout | int) -> str:
        """Close a breakout, a view or its ``breakout_id``; returns the server's notice.

        ``Closed UART1 port 1 on the host.`` One of looper.toml opens again
        at the next start, and the notice says so.

        Raises:
            SimulationRefusedError: If the server refuses it, as for one the
                board code made.
        """
        breakout_id = breakout if isinstance(breakout, int) else breakout.breakout_id
        return self._inspector.close_breakout(breakout_id)

    def _breakout(self, breakout: Breakout | int) -> Breakout:
        """The breakout as the server lists it now."""
        breakout_id = breakout if isinstance(breakout, int) else breakout.breakout_id
        for listed in self._inspector.read_breakouts().breakouts:
            if listed.breakout_id == breakout_id:
                return listed
        raise SimulationRefusedError(f"there is no breakout {breakout_id}")


def _placed(request: BreakoutRequest, port: int | str | None) -> BreakoutRequest:
    """The request with `port` where its kind wants it: a number, a COM port or a link."""
    if port is None:
        return request
    if request.kind in NUMBERED_KINDS:
        if not isinstance(port, int):
            counted = NUMBERED_KINDS[request.kind]
            raise TypeError(f"the port of a {request.kind} breakout is a {counted}, not {port!r}")
        return replace(request, number=port)
    if isinstance(port, int):
        raise TypeError(f"the port of a {request.kind} breakout is a name, not the number {port}")
    if request.kind == BreakoutKind.PTY:
        return replace(request, link=port)
    return replace(request, port=port)
