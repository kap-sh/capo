"""Generated from Smithy shape ``com.amazonaws.s3#ChecksumMode``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

ChecksumMode: TypeAlias = Literal["ENABLED",]


# --- restXml ser/de ---
def to_xml_text(value: ChecksumMode) -> str:
    return value


def serialize_xml(value: ChecksumMode, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
