"""Generated from Smithy shape ``com.amazonaws.s3#ObjectLockEnabled``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ObjectLockEnabled: TypeAlias = Literal["Enabled",]


# --- restXml ser/de ---
def _to_xml_text(value: ObjectLockEnabled) -> str:
    return value


def _from_xml_text(text: str) -> ObjectLockEnabled:
    return cast(ObjectLockEnabled, text)


def _serialize_xml(value: ObjectLockEnabled, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ObjectLockEnabled:
    return _from_xml_text(el.text or "")
