"""The schematic's findings, from the contract into the domain."""

from __future__ import annotations

from looper.domain.model.board_files import DefinitionPlace
from looper.domain.model.schematic import SchematicFinding, SchematicFindings
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def findings_of(listed: contract.SchematicFindingList) -> SchematicFindings:
    """The list as the server made it."""
    return SchematicFindings(
        header_text=listed.header_text,
        pins_source_text=listed.pins_source_text,
        findings=tuple(finding_of(finding) for finding in listed.findings),
        empty_text=listed.empty_text,
        revision=listed.revision,
    )


def finding_of(finding: contract.SchematicFinding) -> SchematicFinding:
    """One finding; its place only where the server names one."""
    place = None
    if finding.HasField("definition_place"):
        place = DefinitionPlace(finding.definition_place.path, finding.definition_place.line)
    return SchematicFinding(
        key=finding.key,
        check=finding.check,
        text=finding.text,
        part_ref=finding.part_ref,
        pin_name=finding.pin_name,
        net_name=finding.net_name,
        node_key=finding.node_key,
        definition_place=place,
        is_hint=finding.is_hint,
    )
