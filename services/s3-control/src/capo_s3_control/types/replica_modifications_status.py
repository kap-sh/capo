"""Generated from Smithy shape ``com.amazonaws.s3control#ReplicaModificationsStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ReplicaModificationsStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: ReplicaModificationsStatus) -> str:
    return value


def _from_xml_text(text: str) -> ReplicaModificationsStatus:
    return cast(ReplicaModificationsStatus, text)


def _serialize_xml(
    value: ReplicaModificationsStatus, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ReplicaModificationsStatus:
    return _from_xml_text(el.text or "")
