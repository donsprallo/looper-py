"""The console a script prints the simulation's sentences to.

looper-srv's sentences carry ``·``, ``×``, ``µ`` and ``→``. On Windows,
Python writes a stream that is not a console window -- the pipe of Git Bash's
terminal, a file, a CI log -- in the legacy code page (cp1252). There ``·``
reaches a UTF-8 terminal as a byte it shows as ``�``, and ``→`` cannot be
written at all: ``print`` raises ``UnicodeEncodeError`` and the test fails
for a sentence. A console window is written in UTF-16 by Python itself and
needs nothing.
"""

from __future__ import annotations

import io
import os
import sys
from collections.abc import Iterable
from typing import TextIO

UTF8 = "utf-8"


def speak_utf8(streams: Iterable[TextIO] | None = None) -> None:
    """Write the standard streams in UTF-8 where Python chose a legacy code page.

    Only a text stream of the interpreter's own kind that is not a console
    window and writes another encoding is changed; one the user set up
    (``PYTHONIOENCODING``, ``-X utf8``, a wrapper of their own) is left as
    it is. Pending output is flushed first, so nothing is written twice or
    lost.
    """
    if os.environ.get("PYTHONIOENCODING"):
        return
    for stream in streams if streams is not None else (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper) and _legacy(stream):
            stream.flush()
            stream.reconfigure(encoding=UTF8, errors="backslashreplace")


def _legacy(stream: io.TextIOWrapper) -> bool:
    """A stream in a code page other than UTF-8, outside a console window."""
    if stream.encoding.replace("_", "-").lower() in {UTF8, "utf8"}:
        return False
    try:
        return not stream.isatty()
    except ValueError:
        return False
