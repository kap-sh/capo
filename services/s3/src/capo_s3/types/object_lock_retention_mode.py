"""Generated from Smithy shape ``com.amazonaws.s3#ObjectLockRetentionMode``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ObjectLockRetentionMode: TypeAlias = Literal[
    "GOVERNANCE",
    "COMPLIANCE",
]


# --- restXml ser/de ---
def _to_xml_text(value: ObjectLockRetentionMode) -> str:
    return value


def _from_xml_text(text: str) -> ObjectLockRetentionMode:
    return cast(ObjectLockRetentionMode, text)


def _serialize_xml(value: ObjectLockRetentionMode, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ObjectLockRetentionMode:
    return _from_xml_text(el.text or "")
