"""Generated from Smithy shape ``com.amazonaws.route53#HostedZoneTier``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

HostedZoneTier: TypeAlias = Literal[
    "STANDARD",
    "ADVANCED",
]


# --- restXml ser/de ---
def _to_xml_text(value: HostedZoneTier) -> str:
    return value


def _from_xml_text(text: str) -> HostedZoneTier:
    return cast(HostedZoneTier, text)


def _serialize_xml(value: HostedZoneTier, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> HostedZoneTier:
    return _from_xml_text(el.text or "")
