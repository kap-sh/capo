"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginRequestPolicyType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginRequestPolicyType: TypeAlias = Literal[
    "managed",
    "custom",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginRequestPolicyType) -> str:
    return value


def _from_xml_text(text: str) -> OriginRequestPolicyType:
    return cast(OriginRequestPolicyType, text)


def _serialize_xml(value: OriginRequestPolicyType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginRequestPolicyType:
    return _from_xml_text(el.text or "")
