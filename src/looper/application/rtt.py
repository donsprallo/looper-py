"""A board's RTT channel from a test: its output read and waited for, input written (BD5).

The bytes come from the event stream, where the server puts every byte
that moves on an RTT channel, so a test reads exactly what the window's
terminal shows. `expect_line` works through the output line by line, the
way a test of a serial console does: each call goes on after the line the
last one matched, and waits for the firmware while no line matches yet.
"""

from __future__ import annotations

import re
import time

from looper.application.event_stream import EventStream
from looper.application.event_window import POLL_SECONDS
from looper.application.ports import Inspector
from looper.domain.model.rtt import RttBlock

#: How the output is decoded; a byte that is no UTF-8 becomes U+FFFD.
ENCODING = "utf-8"


class RttChannel:
    """Up channel `channel` read, down channel `channel` written."""

    def __init__(self, inspector: Inspector, events: EventStream, channel: int) -> None:
        self._inspector = inspector
        self._events = events
        self._channel = channel
        self._next_event_seq = 0
        self._unmatched = b""

    @property
    def channel(self) -> int:
        """The channel's number."""
        return self._channel

    def control_block(self) -> RttBlock:
        """The firmware's control block and its channels now, or the server's sentence why none."""
        return self._inspector.read_rtt()

    def read_text(self, since: int = 0) -> str:
        """The firmware's output on this channel from event number `since` on, to the present.

        Raises:
            SimulationRefusedError: If another client cleared the recording.
        """
        data, _ = self._output_from(since)
        return data.decode(ENCODING, errors="replace")

    def write(self, text: str) -> None:
        """Write `text`, UTF-8, into the down channel of this number for the firmware to read.

        Raises:
            SimulationRefusedError: If there is no such down channel; the
                message is the server's sentence.
        """
        self._inspector.write_rtt(self._channel, text.encode(ENCODING))

    def expect_line(self, pattern: str | re.Pattern[str], timeout_s: float = 5.0) -> str:
        """The next whole line of output that `pattern` is found in, waiting for it.

        Lines are taken in order from the start of the recording; lines
        that do not match are passed over, and the next call goes on after
        the line this one matched. The line comes without its line end.

        Raises:
            TimeoutError: If no such line came within `timeout_s`; the
                message says what the server found of the control block.
        """
        wanted = re.compile(pattern)
        give_up_at = time.monotonic() + timeout_s
        while True:
            line = self._next_line_matching(wanted)
            if line is not None:
                return line
            if time.monotonic() > give_up_at:
                raise TimeoutError(
                    f"no line matching {wanted.pattern!r} on RTT {self._channel} "
                    f"within {timeout_s:g} s; {self.control_block().text}"
                )
            time.sleep(POLL_SECONDS)

    def _next_line_matching(self, wanted: re.Pattern[str]) -> str | None:
        """The next whole line read so far that matches; the ones before it are used up."""
        data, self._next_event_seq = self._output_from(self._next_event_seq)
        self._unmatched += data
        while b"\n" in self._unmatched:
            raw, _, self._unmatched = self._unmatched.partition(b"\n")
            line = raw.decode(ENCODING, errors="replace").removesuffix("\r")
            if wanted.search(line):
                return line
        return None

    def _output_from(self, since: int) -> tuple[bytes, int]:
        """This channel's output from event number `since` on, and where reading goes on."""
        chunks: list[bytes] = []
        reached = since
        while True:
            page = self._events.read(reached)
            chunks.extend(
                one.data
                for one in page.rtt
                if one.channel == self._channel and one.direction == "up"
            )
            if page.next_event_seq <= reached:
                return b"".join(chunks), reached
            reached = page.next_event_seq
