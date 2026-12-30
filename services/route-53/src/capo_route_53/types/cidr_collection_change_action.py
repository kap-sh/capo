"""Generated from Smithy shape ``com.amazonaws.route53#CidrCollectionChangeAction``."""

from typing import Literal, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

CidrCollectionChangeAction: TypeAlias = Literal[
    "PUT",
    "DELETE_IF_EXISTS",
]


# --- restXml ser/de ---
def to_xml_text(value: CidrCollectionChangeAction) -> str:
    return value


def serialize_xml(value: CidrCollectionChangeAction, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
