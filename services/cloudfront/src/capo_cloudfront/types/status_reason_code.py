"""Generated from Smithy shape ``com.amazonaws.cloudfront#StatusReasonCode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

StatusReasonCode: TypeAlias = Literal[
    "domain-control-not-established",
    "http-only-no-covering-certificate",
    "http-only-expired-tenant-certificate",
    "http-only-expired-distribution-certificate",
    "https-distribution-certificate",
    "https-tenant-certificate",
    "not-evaluated",
]


# --- restXml ser/de ---
def to_xml_text(value: StatusReasonCode) -> str:
    return value


def from_xml_text(text: str) -> StatusReasonCode:
    return cast(StatusReasonCode, text)


def serialize_xml(value: StatusReasonCode, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> StatusReasonCode:
    return from_xml_text(el.text or "")
