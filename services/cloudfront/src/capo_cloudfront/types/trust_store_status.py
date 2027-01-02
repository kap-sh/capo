"""Generated from Smithy shape ``com.amazonaws.cloudfront#TrustStoreStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

TrustStoreStatus: TypeAlias = Literal[
    "pending",
    "active",
    "failed",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> TrustStoreStatus:
    return cast(TrustStoreStatus, text)


def _deserialize_xml(el: Element) -> TrustStoreStatus:
    return _from_xml_text(el.text or "")
