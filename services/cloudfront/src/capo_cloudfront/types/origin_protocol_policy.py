"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginProtocolPolicy``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginProtocolPolicy: TypeAlias = Literal[
    "http-only",
    "match-viewer",
    "https-only",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginProtocolPolicy) -> str:
    return value


def _from_xml_text(text: str) -> OriginProtocolPolicy:
    return cast(OriginProtocolPolicy, text)


def _serialize_xml(value: OriginProtocolPolicy, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginProtocolPolicy:
    return _from_xml_text(el.text or "")
