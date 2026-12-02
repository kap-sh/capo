"""Generated from Smithy shape ``com.amazonaws.route53#AZAffinityLocationType``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

AZAffinityLocationType: TypeAlias = Literal[
    "AvailabilityZone",
    "AvailabilityZoneGroup",
    "Region",
    "Partition",
    "Global",
]


# --- restXml ser/de ---
def to_xml_text(value: AZAffinityLocationType) -> str:
    return value


def from_xml_text(text: str) -> AZAffinityLocationType:
    return cast(AZAffinityLocationType, text)


def serialize_xml(value: AZAffinityLocationType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> AZAffinityLocationType:
    return from_xml_text(el.text or "")
