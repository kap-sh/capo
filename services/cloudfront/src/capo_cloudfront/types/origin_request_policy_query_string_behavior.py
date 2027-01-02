"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginRequestPolicyQueryStringBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginRequestPolicyQueryStringBehavior: TypeAlias = Literal[
    "none",
    "whitelist",
    "all",
    "allExcept",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginRequestPolicyQueryStringBehavior) -> str:
    return value


def _from_xml_text(text: str) -> OriginRequestPolicyQueryStringBehavior:
    return cast(OriginRequestPolicyQueryStringBehavior, text)


def _serialize_xml(
    value: OriginRequestPolicyQueryStringBehavior, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginRequestPolicyQueryStringBehavior:
    return _from_xml_text(el.text or "")
