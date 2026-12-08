"""The command line of `looper-srv hardware`, which serves a board at a debug probe.

`looper-srv hardware <looper.toml> [--probe P] [--flash]` attaches to the
chip ``[target]`` names through a probe, optionally writes the firmware
into its flash first, and serves the inspector contract for the board as
`run` does for a simulation: on a free port it names on its ``listening
on`` line, until its standard input closes. `LooperCliRun` starts it.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from looper.infrastructure.looper_cli import LISTEN_ANYWHERE_LOCAL


@dataclass(frozen=True)
class HardwareCommand:
    """How to start the server for a board, and which board.

    Attributes:
        program: The program and its leading arguments, ``("looper-srv",)``.
        definition: The definition whose ``[target]`` names the chip and the
            ELF; the server's own default, ``looper.toml``, when none is named.
        probe: The probe, ``VID:PID[:SERIAL]``, over ``[target] probe``;
            None for the definition's, or the one probe there is.
        flash: Whether to write the firmware into the flash before serving.
    """

    program: tuple[str, ...]
    definition: Path | None = None
    probe: str | None = None
    flash: bool = False

    def arguments(self) -> list[str]:
        """The whole command line."""
        arguments = [*self.program, "hardware"]
        if self.definition is not None:
            arguments.append(str(self.definition))
        arguments.extend(["--listen", LISTEN_ANYWHERE_LOCAL, "--stop-on-stdin-close"])
        if self.probe is not None:
            arguments.extend(["--probe", self.probe])
        if self.flash:
            arguments.append("--flash")
        arguments.extend(["--started-by", "test", "--owner-pid", str(os.getpid())])
        return arguments
