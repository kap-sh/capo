"""Generated from Smithy shape ``com.amazonaws.route53#HostedZoneType``."""

from typing import Literal, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

HostedZoneType: TypeAlias = Literal["PrivateHostedZone",]


# --- restXml ser/de ---
def _to_xml_text(value: HostedZoneType) -> str:
    return value


def _serialize_xml(value: HostedZoneType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
