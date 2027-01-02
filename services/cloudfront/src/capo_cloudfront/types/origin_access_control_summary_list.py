"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginAccessControlSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.origin_access_control_summary

OriginAccessControlSummaryList: TypeAlias = list[
    "capo_cloudfront.types.origin_access_control_summary.OriginAccessControlSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> OriginAccessControlSummaryList:
    import capo_cloudfront.types.origin_access_control_summary

    out: OriginAccessControlSummaryList = []
    for child in el.findall("OriginAccessControlSummary"):
        out.append(
            capo_cloudfront.types.origin_access_control_summary._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> OriginAccessControlSummaryList:
    import capo_cloudfront.types.origin_access_control_summary

    out: OriginAccessControlSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.origin_access_control_summary._deserialize_xml(child)
        )
    return out
