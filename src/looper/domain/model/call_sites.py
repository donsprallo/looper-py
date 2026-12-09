"""Where in the firmware's code an event came from (free).

The event stream carries the line that caused a pin change, a call or an
exchange as a link-time address, ``call_site``; the server names it on
request. 0 means nobody knows: a pin a client drove has no line.
"""

from __future__ import annotations

from dataclasses import dataclass

#: The call site of an event whose line nobody knows.
UNKNOWN_CALL_SITE = 0


@dataclass(frozen=True)
class CallSite:
    """One link-time address of the firmware, named as the server reads it from the build.

    Attributes:
        call_site: The address, as the event stream carries it.
        path: The source file, as the build names it.
        line: The line in it.
        function: The function the line lies in.
        place_text: All three in the server's words, ``app.c:73 in led_toggle()``.
    """

    call_site: int
    path: str
    line: int
    function: str = ""
    place_text: str = ""

    def lies_on(self, path: str, line: int) -> bool:
        """Whether this is `line` of `path`, given as a file name or the end of a path.

        ``app.c`` and ``src/app.c`` both name ``/work/firmware/src/app.c``;
        ``pp.c`` does not, since a path is compared at a directory edge.
        """
        return self.line == line and _ends_at_a_directory_edge(self.path, path)


@dataclass(frozen=True)
class PinChange:
    """A pin changed level.

    Attributes:
        pin_id: The pin.
        sim_us: When, in simulated microseconds.
        high: The level it changed to.
        source: Who changed it: ``firmware``, ``client``, ``chain``, ``graph``,
            ``link`` for a wire of the bench, ...
        call_site: The firmware's line that set it; 0 when nobody knows,
            and always 0 for a pin a client or a chain drove.
        event_seq: Its place in the event stream.
        sender_device: On a bench, for a ``link`` change: the device whose
            pin drove it through a wire, ``thermostat``; empty otherwise.
        late_us: On a loose bench, how much later than its moment the edge
            down a wire reached this device; 0 on time.
    """

    pin_id: int
    sim_us: int
    high: bool
    source: str
    call_site: int = UNKNOWN_CALL_SITE
    event_seq: int = 0
    sender_device: str = ""
    late_us: int = 0

    @property
    def by_firmware(self) -> bool:
        """Whether the firmware set it, rather than a client, a chain or the graph."""
        return self.source == "firmware"


def _ends_at_a_directory_edge(full_path: str, ending: str) -> bool:
    full, wanted = full_path.replace("\\", "/"), ending.replace("\\", "/").lstrip("/")
    return full == wanted or full.endswith("/" + wanted)
