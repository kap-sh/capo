"""Generated from Smithy shape ``com.amazonaws.s3#SessionMode``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

SessionMode: TypeAlias = Literal[
    "ReadOnly",
    "ReadWrite",
]


# --- restXml ser/de ---
def to_xml_text(value: SessionMode) -> str:
    return value


def serialize_xml(value: SessionMode, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
