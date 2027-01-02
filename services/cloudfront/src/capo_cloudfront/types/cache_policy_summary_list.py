"""Generated from Smithy shape ``com.amazonaws.cloudfront#CachePolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.cache_policy_summary

CachePolicySummaryList: TypeAlias = list[
    "capo_cloudfront.types.cache_policy_summary.CachePolicySummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CachePolicySummaryList:
    import capo_cloudfront.types.cache_policy_summary

    out: CachePolicySummaryList = []
    for child in el.findall("CachePolicySummary"):
        out.append(capo_cloudfront.types.cache_policy_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> CachePolicySummaryList:
    import capo_cloudfront.types.cache_policy_summary

    out: CachePolicySummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.cache_policy_summary._deserialize_xml(child))
    return out
