"""Generated from Smithy shape ``com.amazonaws.cloudfront#TrustStoreStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

TrustStoreStatus: TypeAlias = Literal[
    "pending",
    "active",
    "failed",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> TrustStoreStatus:
    return cast(TrustStoreStatus, text)


def deserialize_xml(el: Element) -> TrustStoreStatus:
    return from_xml_text(el.text or "")
