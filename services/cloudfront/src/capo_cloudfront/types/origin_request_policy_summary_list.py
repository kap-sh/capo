"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginRequestPolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.origin_request_policy_summary

OriginRequestPolicySummaryList: TypeAlias = list[
    "capo_cloudfront.types.origin_request_policy_summary.OriginRequestPolicySummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> OriginRequestPolicySummaryList:
    import capo_cloudfront.types.origin_request_policy_summary

    out: OriginRequestPolicySummaryList = []
    for child in el.findall("OriginRequestPolicySummary"):
        out.append(
            capo_cloudfront.types.origin_request_policy_summary._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> OriginRequestPolicySummaryList:
    import capo_cloudfront.types.origin_request_policy_summary

    out: OriginRequestPolicySummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.origin_request_policy_summary._deserialize_xml(child)
        )
    return out
