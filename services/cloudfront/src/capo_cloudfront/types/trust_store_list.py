"""Generated from Smithy shape ``com.amazonaws.cloudfront#TrustStoreList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.trust_store_summary

TrustStoreList: TypeAlias = list[
    "capo_cloudfront.types.trust_store_summary.TrustStoreSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> TrustStoreList:
    import capo_cloudfront.types.trust_store_summary

    out: TrustStoreList = []
    for child in el.findall("TrustStoreSummary"):
        out.append(capo_cloudfront.types.trust_store_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> TrustStoreList:
    import capo_cloudfront.types.trust_store_summary

    out: TrustStoreList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.trust_store_summary._deserialize_xml(child))
    return out
