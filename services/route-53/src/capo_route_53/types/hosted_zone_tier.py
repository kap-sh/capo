"""Generated from Smithy shape ``com.amazonaws.route53#HostedZoneTier``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

HostedZoneTier: TypeAlias = Literal[
    "STANDARD",
    "ADVANCED",
]


# --- restXml ser/de ---
def to_xml_text(value: HostedZoneTier) -> str:
    return value


def from_xml_text(text: str) -> HostedZoneTier:
    return cast(HostedZoneTier, text)


def serialize_xml(value: HostedZoneTier, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> HostedZoneTier:
    return from_xml_text(el.text or "")
