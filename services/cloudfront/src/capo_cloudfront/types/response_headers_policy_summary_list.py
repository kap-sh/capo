"""Generated from Smithy shape ``com.amazonaws.cloudfront#ResponseHeadersPolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.response_headers_policy_summary

ResponseHeadersPolicySummaryList: TypeAlias = list[
    "capo_cloudfront.types.response_headers_policy_summary.ResponseHeadersPolicySummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ResponseHeadersPolicySummaryList:
    import capo_cloudfront.types.response_headers_policy_summary

    out: ResponseHeadersPolicySummaryList = []
    for child in el.findall("ResponseHeadersPolicySummary"):
        out.append(
            capo_cloudfront.types.response_headers_policy_summary._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> ResponseHeadersPolicySummaryList:
    import capo_cloudfront.types.response_headers_policy_summary

    out: ResponseHeadersPolicySummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.response_headers_policy_summary._deserialize_xml(
                child
            )
        )
    return out
