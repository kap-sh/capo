"""Generated from Smithy shape ``com.amazonaws.s3#ObjectLockLegalHoldStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ObjectLockLegalHoldStatus: TypeAlias = Literal[
    "ON",
    "OFF",
]


# --- restXml ser/de ---
def _to_xml_text(value: ObjectLockLegalHoldStatus) -> str:
    return value


def _from_xml_text(text: str) -> ObjectLockLegalHoldStatus:
    return cast(ObjectLockLegalHoldStatus, text)


def _serialize_xml(value: ObjectLockLegalHoldStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ObjectLockLegalHoldStatus:
    return _from_xml_text(el.text or "")
