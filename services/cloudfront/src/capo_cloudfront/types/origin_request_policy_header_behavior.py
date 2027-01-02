"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginRequestPolicyHeaderBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginRequestPolicyHeaderBehavior: TypeAlias = Literal[
    "none",
    "whitelist",
    "allViewer",
    "allViewerAndWhitelistCloudFront",
    "allExcept",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginRequestPolicyHeaderBehavior) -> str:
    return value


def _from_xml_text(text: str) -> OriginRequestPolicyHeaderBehavior:
    return cast(OriginRequestPolicyHeaderBehavior, text)


def _serialize_xml(
    value: OriginRequestPolicyHeaderBehavior, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginRequestPolicyHeaderBehavior:
    return _from_xml_text(el.text or "")
