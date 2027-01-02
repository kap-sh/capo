"""Generated from Smithy shape ``com.amazonaws.cloudfront#StatusReasonCode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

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
def _from_xml_text(text: str) -> StatusReasonCode:
    return cast(StatusReasonCode, text)


def _deserialize_xml(el: Element) -> StatusReasonCode:
    return _from_xml_text(el.text or "")
