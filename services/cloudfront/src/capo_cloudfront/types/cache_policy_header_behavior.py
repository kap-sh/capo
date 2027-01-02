"""Generated from Smithy shape ``com.amazonaws.cloudfront#CachePolicyHeaderBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

CachePolicyHeaderBehavior: TypeAlias = Literal[
    "none",
    "whitelist",
]


# --- restXml ser/de ---
def _to_xml_text(value: CachePolicyHeaderBehavior) -> str:
    return value


def _from_xml_text(text: str) -> CachePolicyHeaderBehavior:
    return cast(CachePolicyHeaderBehavior, text)


def _serialize_xml(value: CachePolicyHeaderBehavior, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> CachePolicyHeaderBehavior:
    return _from_xml_text(el.text or "")
