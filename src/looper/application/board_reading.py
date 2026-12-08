"""Reading the device as a block diagram, and its live state.

A mixin of `Simulation`, so that both files stay readable. The picture is
the server's -- it joins looper.toml, component.toml and contract.toml with
what the board code registered, and says per port what in the signal graph
drives and reads it -- so this only asks. In a project's code without a
simulation and at a probe the server reads the device from the files alone
(``board.source`` is ``files``).
"""

from __future__ import annotations

from looper.application.ports import Inspector
from looper.domain.model.board import Board
from looper.domain.model.board_state import BoardState
from looper.domain.model.schematic import SchematicFindings


class BoardReading:
    """The board of the running image and its live state."""

    _inspector: Inspector

    def board(self, image: str = "") -> Board:
        """The device as a block diagram: the MCU, ports, buses with their taps, devices, parts.

        ``image="boot"`` marks the devices that image does not compile
        (``node.outside_image``); empty is every image.

        ``board.port("ZC").driven_by_text`` names what drives a pin in the
        applied signal graph; ``board.bus("SPI1").tap("AS8510").text`` is
        where a chip hangs, ``CS 0``. Read it again when a `board_state`
        names another `revision`.

        Raises:
            SimulationRefusedError: If the server shows no board here; the
                message is the server's sentence.
        """
        return self._inspector.read_board(image)

    def board_state(self) -> BoardState:
        """The board's live state now: pin levels and values, exchanges per tap and per bus.

        ``state.tap("device:SPI1:0").exchanges`` counts a chip's exchanges,
        ``state.rail("SPI1").last_us`` says when its bus last carried one.

        Raises:
            SimulationRefusedError: If the server shows no board here; the
                message is the server's sentence.
        """
        return self._inspector.read_board_state()

    def schematic_findings(self, hints: bool = False) -> SchematicFindings:
        """The board's schematic (``[schematic]`` of looper.toml) checked against the files (Pro).

        ``findings.defects`` are the findings that are no hints;
        ``hints=True`` adds an IC looper has no device for (``S10``). Without
        ``[schematic]`` the list is empty and ``empty_text`` says how to name one.

        Raises:
            ProFeatureLockedError: If the server's licence does not unlock the checks.
            SimulationRefusedError: If the server cannot read the board's files.
        """
        return self._inspector.read_schematic_findings(hints)
