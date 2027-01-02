"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginRequestPolicyCookieBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginRequestPolicyCookieBehavior: TypeAlias = Literal[
    "none",
    "whitelist",
    "all",
    "allExcept",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginRequestPolicyCookieBehavior) -> str:
    return value


def _from_xml_text(text: str) -> OriginRequestPolicyCookieBehavior:
    return cast(OriginRequestPolicyCookieBehavior, text)


def _serialize_xml(
    value: OriginRequestPolicyCookieBehavior, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginRequestPolicyCookieBehavior:
    return _from_xml_text(el.text or "")
