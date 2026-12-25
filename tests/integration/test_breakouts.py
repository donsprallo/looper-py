"""Breakouts on blinky, run in looper-srv (#10): host programs talk to the firmware.

- python-can's socketcand interface on CAN1: blinky's status frame 0x100
  arrives with its simulated time, a command 0x101 the host sends enters CAN1
  and is recorded as sent by ``host``;
- pyserial over ``socket://`` on UART1: blinky's greeting arrives and what
  pyserial writes is echoed. blinky's board code puts a Terminal on UART1's
  port 0, which a breakout is refused on, so this runs on a copy of blinky
  without it, as looper-srv's conformance suite does;
- a second breakout on a port, the terminal's port and SPI1 are refused with
  the server's sentences, and a close says what it did.

Needs a looper-docs checkout beside this one, a C compiler, and a looper-srv
that breaks buses out; skips without them. The pyserial and python-can
examples skip without those packages (both are in the dev group).
"""

from __future__ import annotations

import importlib.util
import shutil
import socket
import time
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any

import pytest

import looper
from fixture_lock import simulation_of
from server_under_test import FIXTURES, server_command

DEFINITION = FIXTURES / "blinky" / "looper.toml"
STATUS, COMMAND = 0x100, 0x101
GREETING = b"Hello World\n"
#: What takes the place of blinky's terminal on UART1's port 0 in the copy: nothing, warning-free.
UNATTACHED = "    (void)terminal;\n    (void)terminal_state;\n"
TERMINAL = (
    "UART1 port 0 has Terminal on it, attached in the board code; "
    "a breakout needs a port of its own."
)
SPI = (
    "SPI1 cannot be broken out: the firmware waits inside each transfer, "
    "and the host cannot answer in time. UART, CAN and Ethernet can."
)
#: How long a host program waits for what the firmware sent, in wall-clock seconds.
READ_SECONDS = 0.2
#: How many steps of simulated time a test runs at most until an answer came.
STEPS = 20


def _skip_without_a_simulation() -> None:
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")


def _started(definition: Path) -> looper.Simulation:
    started = looper.run(definition, virtual=True, server=server_command())
    if "breakouts" not in started.description.capabilities:
        started.close()
        pytest.skip("the server breaks no bus out to the host")
    return started


def _free_number() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return int(probe.getsockname()[1])


@pytest.fixture(scope="module")
def simulation() -> Iterator[looper.Simulation]:
    """Blinky as it is, on a halted clock: no breakout until a test opens one."""
    _skip_without_a_simulation()
    with simulation_of(DEFINITION), _started(DEFINITION) as started:
        yield started


@pytest.fixture(scope="module")
def unattached(tmp_path_factory: pytest.TempPathFactory) -> Iterator[looper.Simulation]:
    """A copy of blinky whose board code leaves UART1's port 0 free for a breakout."""
    _skip_without_a_simulation()
    copy = tmp_path_factory.mktemp("breakout") / "blinky"
    shutil.copytree(DEFINITION.parent, copy, ignore=shutil.ignore_patterns("build"))
    main = copy / "src" / "main.c"
    lines = main.read_text(encoding="utf-8").splitlines(keepends=True)
    main.write_text(
        "".join(UNATTACHED if "looper_uart_attach" in line else line for line in lines),
        encoding="utf-8",
    )
    with _started(copy / "looper.toml") as started:
        yield started


def test_python_can_talks_to_can1_through_socketcand(simulation: looper.Simulation) -> None:
    if importlib.util.find_spec("can") is None:
        pytest.skip("python-can is not installed")
    import can

    breakout = simulation.open_breakout("CAN1", as_="socketcand", port=_free_number())
    bus = can.Bus(interface="socketcand", host="127.0.0.1", port=breakout.number, channel="can1")
    try:
        status = _first_frame(simulation, bus, STATUS)
        bus.send(can.Message(arbitration_id=COMMAND, data=[1, 1], is_extended_id=False))
        sent = _host_frames(simulation, "CAN1")
    finally:
        bus.shutdown()
        simulation.close_breakout(breakout)

    assert status.timestamp == pytest.approx(0.5, abs=0.01)
    assert (sent[0].address, sent[0].payload, sent[0].sender_text) == (COMMAND, b"\x01\x01", "host")
    assert sent[0].host_text.startswith(f"From the host through {breakout.where_text} · entered at")


def test_pyserial_talks_to_uart1_over_tcp(unattached: looper.Simulation) -> None:
    if importlib.util.find_spec("serial") is None:
        pytest.skip("pyserial is not installed")
    import serial  # type: ignore[import-untyped]  # pyserial has no type stubs

    breakout = unattached.open_breakout("UART1", as_="tcp")
    port = serial.serial_for_url(f"socket://127.0.0.1:{breakout.number}", timeout=READ_SECONDS)
    try:
        greeting = _read_until(unattached, port, GREETING, step_s=0.1)
        port.write(b"ping\r\n")
        echoed = _read_until(unattached, port, b"ping\r\n", step_s=0.02)
        sent = _host_frames(unattached, "UART1")
    finally:
        port.close()
        unattached.close_breakout(breakout)

    assert GREETING in greeting
    assert b"ping\r\n" in echoed
    # The server records a UART's reception byte by byte, each byte as the read's response.
    assert b"".join(exchange.response for exchange in sent) == b"ping\r\n"
    assert {exchange.sender_text for exchange in sent} == {"host"}


def test_a_breakout_says_where_the_host_reaches_it(simulation: looper.Simulation) -> None:
    opened = simulation.open_breakout("UART1", as_="tcp", uart_port=1)
    try:
        listed = simulation.breakouts().on("UART1", uart_port=1)
        again = _refusal(lambda: simulation.open_breakout("UART1", as_="tcp", uart_port=1))
    finally:
        closed = simulation.close_breakout(opened)

    assert opened.where_text == f"127.0.0.1:{opened.number}"
    assert opened.notice_text.startswith(f"UART1 port 1 is on the host as {opened.where_text}.")
    assert (listed.breakout_id, listed.kind) == (opened.breakout_id, looper.BreakoutKind.TCP)
    assert again == (
        f"UART1 port 1 is on the host as {opened.where_text} already. One breakout per UART port."
    )
    assert closed == "Closed UART1 port 1 on the host."


def test_the_terminal_s_port_and_spi1_are_refused(simulation: looper.Simulation) -> None:
    assert _refusal(lambda: simulation.open_breakout("UART1", as_="tcp")) == TERMINAL
    assert _refusal(lambda: simulation.open_breakout("SPI1", as_="tcp")) == SPI


def test_can1_offers_socketcand(simulation: looper.Simulation) -> None:
    option = simulation.breakout_kinds("CAN1").kind("socketcand")

    assert (option.available, option.preselected, option.number_text) == (True, True, "29536")


def _first_frame(simulation: looper.Simulation, bus: Any, wanted_id: int) -> Any:
    """Run in steps of 100 ms until the host program received a frame `wanted_id`."""
    for _ in range(STEPS):
        simulation.advance(0.1)
        while (message := bus.recv(timeout=READ_SECONDS)) is not None:
            if message.arbitration_id == wanted_id:
                return message
    raise AssertionError(f"no frame 0x{wanted_id:X} reached the host")


def _read_until(simulation: looper.Simulation, port: Any, wanted: bytes, step_s: float) -> bytes:
    """Run in steps, reading what the firmware sent, until `wanted` was among it."""
    got = b""
    for _ in range(STEPS):
        simulation.advance(step_s)
        got += port.read(4096)
        if wanted in got:
            break
    return got


def _host_frames(simulation: looper.Simulation, bus: str) -> tuple[looper.Exchange, ...]:
    """What a host program sent on `bus`, once a run let it in."""
    for _ in range(STEPS):
        time.sleep(READ_SECONDS)
        simulation.advance(0.01)
        sent = simulation.bus_records(bus, sender="host")
        if sent:
            return sent
    return ()


def _refusal(open_one: Callable[[], object]) -> str:
    with pytest.raises(looper.SimulationRefusedError) as refused:
        open_one()
    return str(refused.value)
