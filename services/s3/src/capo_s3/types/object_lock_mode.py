"""Generated from Smithy shape ``com.amazonaws.s3#ObjectLockMode``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ObjectLockMode: TypeAlias = Literal[
    "GOVERNANCE",
    "COMPLIANCE",
]


# --- restXml ser/de ---
def _to_xml_text(value: ObjectLockMode) -> str:
    return value


def _from_xml_text(text: str) -> ObjectLockMode:
    return cast(ObjectLockMode, text)


def _serialize_xml(value: ObjectLockMode, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ObjectLockMode:
    return _from_xml_text(el.text or "")
