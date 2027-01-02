"""Generated from Smithy shape ``com.amazonaws.s3control#ExistingObjectReplicationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ExistingObjectReplicationStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: ExistingObjectReplicationStatus) -> str:
    return value


def _from_xml_text(text: str) -> ExistingObjectReplicationStatus:
    return cast(ExistingObjectReplicationStatus, text)


def _serialize_xml(
    value: ExistingObjectReplicationStatus, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ExistingObjectReplicationStatus:
    return _from_xml_text(el.text or "")
