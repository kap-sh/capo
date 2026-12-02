"""Generated from Smithy shape ``com.amazonaws.route53#ChangeGuardrailStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

ChangeGuardrailStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restXml ser/de ---
def to_xml_text(value: ChangeGuardrailStatus) -> str:
    return value


def from_xml_text(text: str) -> ChangeGuardrailStatus:
    return cast(ChangeGuardrailStatus, text)


def serialize_xml(value: ChangeGuardrailStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> ChangeGuardrailStatus:
    return from_xml_text(el.text or "")
