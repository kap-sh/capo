"""Generated from Smithy shape ``com.amazonaws.cloudfront#ReferrerPolicyList``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

ReferrerPolicyList: TypeAlias = Literal[
    "no-referrer",
    "no-referrer-when-downgrade",
    "origin",
    "origin-when-cross-origin",
    "same-origin",
    "strict-origin",
    "strict-origin-when-cross-origin",
    "unsafe-url",
]


# --- restXml ser/de ---
def _to_xml_text(value: ReferrerPolicyList) -> str:
    return value


def _from_xml_text(text: str) -> ReferrerPolicyList:
    return cast(ReferrerPolicyList, text)


def _serialize_xml(value: ReferrerPolicyList, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ReferrerPolicyList:
    return _from_xml_text(el.text or "")
