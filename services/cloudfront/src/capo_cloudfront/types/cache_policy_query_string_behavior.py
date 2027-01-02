"""Generated from Smithy shape ``com.amazonaws.cloudfront#CachePolicyQueryStringBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

CachePolicyQueryStringBehavior: TypeAlias = Literal[
    "none",
    "whitelist",
    "allExcept",
    "all",
]


# --- restXml ser/de ---
def _to_xml_text(value: CachePolicyQueryStringBehavior) -> str:
    return value


def _from_xml_text(text: str) -> CachePolicyQueryStringBehavior:
    return cast(CachePolicyQueryStringBehavior, text)


def _serialize_xml(
    value: CachePolicyQueryStringBehavior, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> CachePolicyQueryStringBehavior:
    return _from_xml_text(el.text or "")
