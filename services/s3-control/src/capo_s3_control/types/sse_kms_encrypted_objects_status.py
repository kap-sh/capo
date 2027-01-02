"""Generated from Smithy shape ``com.amazonaws.s3control#SseKmsEncryptedObjectsStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

SseKmsEncryptedObjectsStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: SseKmsEncryptedObjectsStatus) -> str:
    return value


def _from_xml_text(text: str) -> SseKmsEncryptedObjectsStatus:
    return cast(SseKmsEncryptedObjectsStatus, text)


def _serialize_xml(
    value: SseKmsEncryptedObjectsStatus, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> SseKmsEncryptedObjectsStatus:
    return _from_xml_text(el.text or "")
