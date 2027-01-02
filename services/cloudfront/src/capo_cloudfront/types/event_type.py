"""Generated from Smithy shape ``com.amazonaws.cloudfront#EventType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

EventType: TypeAlias = Literal[
    "viewer-request",
    "viewer-response",
    "origin-request",
    "origin-response",
]


# --- restXml ser/de ---
def _to_xml_text(value: EventType) -> str:
    return value


def _from_xml_text(text: str) -> EventType:
    return cast(EventType, text)


def _serialize_xml(value: EventType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> EventType:
    return _from_xml_text(el.text or "")
