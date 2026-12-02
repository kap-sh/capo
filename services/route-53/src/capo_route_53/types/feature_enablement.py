"""Generated from Smithy shape ``com.amazonaws.route53#FeatureEnablement``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

FeatureEnablement: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restXml ser/de ---
def to_xml_text(value: FeatureEnablement) -> str:
    return value


def from_xml_text(text: str) -> FeatureEnablement:
    return cast(FeatureEnablement, text)


def serialize_xml(value: FeatureEnablement, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> FeatureEnablement:
    return from_xml_text(el.text or "")
