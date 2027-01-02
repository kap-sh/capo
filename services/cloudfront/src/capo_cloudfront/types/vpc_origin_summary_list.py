"""Generated from Smithy shape ``com.amazonaws.cloudfront#VpcOriginSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.vpc_origin_summary

VpcOriginSummaryList: TypeAlias = list[
    "capo_cloudfront.types.vpc_origin_summary.VpcOriginSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> VpcOriginSummaryList:
    import capo_cloudfront.types.vpc_origin_summary

    out: VpcOriginSummaryList = []
    for child in el.findall("VpcOriginSummary"):
        out.append(capo_cloudfront.types.vpc_origin_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> VpcOriginSummaryList:
    import capo_cloudfront.types.vpc_origin_summary

    out: VpcOriginSummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.vpc_origin_summary._deserialize_xml(child))
    return out
