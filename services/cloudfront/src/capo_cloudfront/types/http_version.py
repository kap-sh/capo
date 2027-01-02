"""Generated from Smithy shape ``com.amazonaws.cloudfront#HttpVersion``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

HttpVersion: TypeAlias = Literal[
    "http1.1",
    "http2",
    "http3",
    "http2and3",
]


# --- restXml ser/de ---
def _to_xml_text(value: HttpVersion) -> str:
    return value


def _from_xml_text(text: str) -> HttpVersion:
    return cast(HttpVersion, text)


def _serialize_xml(value: HttpVersion, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> HttpVersion:
    return _from_xml_text(el.text or "")
