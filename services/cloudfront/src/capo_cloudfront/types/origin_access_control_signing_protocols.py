"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginAccessControlSigningProtocols``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginAccessControlSigningProtocols: TypeAlias = Literal[
    "sigv4",
    "sigv4a",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginAccessControlSigningProtocols) -> str:
    return value


def _from_xml_text(text: str) -> OriginAccessControlSigningProtocols:
    return cast(OriginAccessControlSigningProtocols, text)


def _serialize_xml(
    value: OriginAccessControlSigningProtocols, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginAccessControlSigningProtocols:
    return _from_xml_text(el.text or "")
