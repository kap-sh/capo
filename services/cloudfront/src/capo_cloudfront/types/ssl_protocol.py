"""Generated from Smithy shape ``com.amazonaws.cloudfront#SslProtocol``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

SslProtocol: TypeAlias = Literal[
    "SSLv3",
    "TLSv1",
    "TLSv1.1",
    "TLSv1.2",
]


# --- restXml ser/de ---
def _to_xml_text(value: SslProtocol) -> str:
    return value


def _from_xml_text(text: str) -> SslProtocol:
    return cast(SslProtocol, text)


def _serialize_xml(value: SslProtocol, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> SslProtocol:
    return _from_xml_text(el.text or "")
