"""The board's schematic checked against the firmware's files (KiCad bridge, Pro).

The server reads the schematic `looper.toml` names (``[schematic]``) and
checks it against what looper knows of the board: a part it claims is in the
schematic, a device's line reaches the pin looper.toml says, a bus line its
bus's pin. Each finding is the server's: its sentence, the check that found
it (``S3``), the part, pin and net it is about, the board node and the line of
looper.toml. Nothing here is worked out on this side.
"""

from __future__ import annotations

from dataclasses import dataclass

from looper.domain.model.board_files import DefinitionPlace


@dataclass(frozen=True)
class SchematicFinding:
    """One finding of the schematic's checks.

    Attributes:
        key: Stable across runs, the check and its subject: ``S3:store:CS``.
        check: ``S1`` to ``S10``.
        text: ``store: CS lies at PA3 in the schematic, looper.toml says PA4.``
        part_ref: The schematic's part it is about, ``U3``; empty for none.
        pin_name: The pin as looper names it, ``PA4``; empty for none.
        net_name: The net, ``AS8510_CS``; empty for none.
        node_key: The board node it is about, ``device:store``; empty for none.
        definition_place: Where looper.toml says what it checks; None for none.
        is_hint: An IC looper has no device for (``S10``): a hint, not a defect.
    """

    key: str
    check: str
    text: str
    part_ref: str = ""
    pin_name: str = ""
    net_name: str = ""
    node_key: str = ""
    definition_place: DefinitionPlace | None = None
    is_hint: bool = False


@dataclass(frozen=True)
class SchematicFindings:
    """The findings of one check of the schematic, with what it was checked against.

    Attributes:
        header_text: ``blinky.kicad_sch · KiCad 9.0.0 · rev B · 19 parts, 26 nets``.
        pins_source_text: Where the pins came from: ``Pins from the files``,
            ``Pins from the files and the running board code``.
        findings: In the order of the checks.
        empty_text: Why the list is empty: no ``[schematic]``, a schematic that
            cannot be read, or one that agrees; empty while there are findings.
        revision: The board's revision the check was made against.
    """

    header_text: str = ""
    pins_source_text: str = ""
    findings: tuple[SchematicFinding, ...] = ()
    empty_text: str = ""
    revision: int = 0

    @property
    def defects(self) -> tuple[SchematicFinding, ...]:
        """The findings that are no hints."""
        return tuple(finding for finding in self.findings if not finding.is_hint)
