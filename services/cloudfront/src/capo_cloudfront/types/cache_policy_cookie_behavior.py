"""Generated from Smithy shape ``com.amazonaws.cloudfront#CachePolicyCookieBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

CachePolicyCookieBehavior: TypeAlias = Literal[
    "none",
    "whitelist",
    "allExcept",
    "all",
]


# --- restXml ser/de ---
def _to_xml_text(value: CachePolicyCookieBehavior) -> str:
    return value


def _from_xml_text(text: str) -> CachePolicyCookieBehavior:
    return cast(CachePolicyCookieBehavior, text)


def _serialize_xml(value: CachePolicyCookieBehavior, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> CachePolicyCookieBehavior:
    return _from_xml_text(el.text or "")
