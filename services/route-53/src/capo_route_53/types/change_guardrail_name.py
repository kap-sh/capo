"""Generated from Smithy shape ``com.amazonaws.route53#ChangeGuardrailName``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

ChangeGuardrailName: TypeAlias = Literal[
    "NS_FORMAT_CHECK",
    "NS_DELEGATION_AUTHORITY_CHECK",
    "NS_OCCLUSION_CHECK",
    "ALIAS_TARGET_CHECK",
    "ACTIVE_RECORD_CHECK",
    "ACTIVE_DELEGATION_CHECK",
]


# --- restXml ser/de ---
def _to_xml_text(value: ChangeGuardrailName) -> str:
    return value


def _from_xml_text(text: str) -> ChangeGuardrailName:
    return cast(ChangeGuardrailName, text)


def _serialize_xml(value: ChangeGuardrailName, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ChangeGuardrailName:
    return _from_xml_text(el.text or "")
