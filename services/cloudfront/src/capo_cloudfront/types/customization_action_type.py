"""Generated from Smithy shape ``com.amazonaws.cloudfront#CustomizationActionType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

CustomizationActionType: TypeAlias = Literal[
    "override",
    "disable",
]


# --- restXml ser/de ---
def _to_xml_text(value: CustomizationActionType) -> str:
    return value


def _from_xml_text(text: str) -> CustomizationActionType:
    return cast(CustomizationActionType, text)


def _serialize_xml(value: CustomizationActionType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> CustomizationActionType:
    return _from_xml_text(el.text or "")
