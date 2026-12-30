"""Generated from Smithy shape ``com.amazonaws.s3#Tier``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

Tier: TypeAlias = Literal[
    "Standard",
    "Bulk",
    "Expedited",
]


# --- restXml ser/de ---
def to_xml_text(value: Tier) -> str:
    return value


def serialize_xml(value: Tier, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
