"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginHttpVersion``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

"""HTTP version CloudFront uses for connections to a custom or VPC origin. http2 negotiates HTTP/2 via ALPN, with automatic fallback to HTTP/1.1 if the origin does not support HTTP/2. CloudFront uses HTTP/2 only over TLS 1.2 or later; otherwise it uses HTTP/1.1. When absent, HTTP/1.1 is used."""
OriginHttpVersion: TypeAlias = Literal[
    "http1.1",
    "http2",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginHttpVersion) -> str:
    return value


def _from_xml_text(text: str) -> OriginHttpVersion:
    return cast(OriginHttpVersion, text)


def _serialize_xml(value: OriginHttpVersion, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginHttpVersion:
    return _from_xml_text(el.text or "")
