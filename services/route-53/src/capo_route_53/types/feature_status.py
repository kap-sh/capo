"""Generated from Smithy shape ``com.amazonaws.route53#FeatureStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

FeatureStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
    "ENABLING",
    "DISABLING",
]


# --- restXml ser/de ---
def to_xml_text(value: FeatureStatus) -> str:
    return value


def from_xml_text(text: str) -> FeatureStatus:
    return cast(FeatureStatus, text)


def serialize_xml(value: FeatureStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> FeatureStatus:
    return from_xml_text(el.text or "")
