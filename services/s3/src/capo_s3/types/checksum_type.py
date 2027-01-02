"""Generated from Smithy shape ``com.amazonaws.s3#ChecksumType``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ChecksumType: TypeAlias = Literal[
    "COMPOSITE",
    "FULL_OBJECT",
]


# --- restXml ser/de ---
def _to_xml_text(value: ChecksumType) -> str:
    return value


def _from_xml_text(text: str) -> ChecksumType:
    return cast(ChecksumType, text)


def _serialize_xml(value: ChecksumType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ChecksumType:
    return _from_xml_text(el.text or "")
