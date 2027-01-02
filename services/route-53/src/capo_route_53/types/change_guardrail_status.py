"""Generated from Smithy shape ``com.amazonaws.route53#ChangeGuardrailStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

ChangeGuardrailStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restXml ser/de ---
def _to_xml_text(value: ChangeGuardrailStatus) -> str:
    return value


def _from_xml_text(text: str) -> ChangeGuardrailStatus:
    return cast(ChangeGuardrailStatus, text)


def _serialize_xml(value: ChangeGuardrailStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ChangeGuardrailStatus:
    return _from_xml_text(el.text or "")
