"""Generated from Smithy shape ``com.amazonaws.cloudfront#ServeOn``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

ServeOn: TypeAlias = Literal[
    "any",
    "anycast-ip-list-only",
]


# --- restXml ser/de ---
def to_xml_text(value: ServeOn) -> str:
    return value


def from_xml_text(text: str) -> ServeOn:
    return cast(ServeOn, text)


def serialize_xml(value: ServeOn, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> ServeOn:
    return from_xml_text(el.text or "")
