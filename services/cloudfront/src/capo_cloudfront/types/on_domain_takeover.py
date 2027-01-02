"""Generated from Smithy shape ``com.amazonaws.cloudfront#OnDomainTakeover``."""

from typing import Literal, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

OnDomainTakeover: TypeAlias = Literal[
    "allow",
    "reject",
]


# --- restXml ser/de ---
def _to_xml_text(value: OnDomainTakeover) -> str:
    return value


def _serialize_xml(value: OnDomainTakeover, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
