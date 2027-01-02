"""Generated from Smithy shape ``com.amazonaws.s3control#ReplicationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ReplicationStatus: TypeAlias = Literal[
    "COMPLETED",
    "FAILED",
    "REPLICA",
    "NONE",
]


# --- restXml ser/de ---
def _to_xml_text(value: ReplicationStatus) -> str:
    return value


def _from_xml_text(text: str) -> ReplicationStatus:
    return cast(ReplicationStatus, text)


def _serialize_xml(value: ReplicationStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ReplicationStatus:
    return _from_xml_text(el.text or "")
