"""Generated from Smithy shape ``com.amazonaws.cloudfront#OnDomainTakeover``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OnDomainTakeover: TypeAlias = Literal[
    "allow",
    "reject",
]


# --- restXml ser/de ---
def to_xml_text(value: OnDomainTakeover) -> str:
    return value


def from_xml_text(text: str) -> OnDomainTakeover:
    return cast(OnDomainTakeover, text)


def serialize_xml(value: OnDomainTakeover, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> OnDomainTakeover:
    return from_xml_text(el.text or "")
