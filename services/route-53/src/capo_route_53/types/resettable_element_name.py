"""Generated from Smithy shape ``com.amazonaws.route53#ResettableElementName``."""

from typing import Literal, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

ResettableElementName: TypeAlias = Literal[
    "FullyQualifiedDomainName",
    "Regions",
    "ResourcePath",
    "ChildHealthChecks",
]


# --- restXml ser/de ---
def to_xml_text(value: ResettableElementName) -> str:
    return value


def serialize_xml(value: ResettableElementName, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
