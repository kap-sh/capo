"""Generated from Smithy shape ``com.amazonaws.s3control#Permission``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

Permission: TypeAlias = Literal[
    "READ",
    "WRITE",
    "READWRITE",
]


# --- restXml ser/de ---
def _to_xml_text(value: Permission) -> str:
    return value


def _from_xml_text(text: str) -> Permission:
    return cast(Permission, text)


def _serialize_xml(value: Permission, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> Permission:
    return _from_xml_text(el.text or "")
