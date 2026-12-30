"""Generated from Smithy shape ``com.amazonaws.route53#ChangeHistorySortOrder``."""

from typing import Literal, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

ChangeHistorySortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- restXml ser/de ---
def to_xml_text(value: ChangeHistorySortOrder) -> str:
    return value


def serialize_xml(value: ChangeHistorySortOrder, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
