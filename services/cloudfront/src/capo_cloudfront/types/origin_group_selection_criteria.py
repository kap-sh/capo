"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginGroupSelectionCriteria``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginGroupSelectionCriteria: TypeAlias = Literal[
    "default",
    "media-quality-based",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginGroupSelectionCriteria) -> str:
    return value


def _from_xml_text(text: str) -> OriginGroupSelectionCriteria:
    return cast(OriginGroupSelectionCriteria, text)


def _serialize_xml(
    value: OriginGroupSelectionCriteria, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginGroupSelectionCriteria:
    return _from_xml_text(el.text or "")
