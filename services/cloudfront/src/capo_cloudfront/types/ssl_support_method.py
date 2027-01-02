"""Generated from Smithy shape ``com.amazonaws.cloudfront#SSLSupportMethod``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

SSLSupportMethod: TypeAlias = Literal[
    "sni-only",
    "vip",
    "static-ip",
]


# --- restXml ser/de ---
def _to_xml_text(value: SSLSupportMethod) -> str:
    return value


def _from_xml_text(text: str) -> SSLSupportMethod:
    return cast(SSLSupportMethod, text)


def _serialize_xml(value: SSLSupportMethod, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> SSLSupportMethod:
    return _from_xml_text(el.text or "")
