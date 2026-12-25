"""What is inside the payload of a frame: pure functions, usable without a simulation.

Each module reads one protocol out of bytes a test already has, and says in a
sentence why it cannot. Nothing here talks to looper-srv, so the same
functions read a recording of a real device.
"""

from __future__ import annotations

from looper.decoding import tecmp, xcp

__all__ = ["tecmp", "xcp"]
