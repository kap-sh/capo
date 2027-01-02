"""Generated from Smithy shape ``com.amazonaws.s3control#ReplicationTimeStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ReplicationTimeStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: ReplicationTimeStatus) -> str:
    return value


def _from_xml_text(text: str) -> ReplicationTimeStatus:
    return cast(ReplicationTimeStatus, text)


def _serialize_xml(value: ReplicationTimeStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ReplicationTimeStatus:
    return _from_xml_text(el.text or "")
