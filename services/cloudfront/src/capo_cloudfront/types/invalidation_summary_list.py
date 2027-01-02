"""Generated from Smithy shape ``com.amazonaws.cloudfront#InvalidationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.invalidation_summary

InvalidationSummaryList: TypeAlias = list[
    "capo_cloudfront.types.invalidation_summary.InvalidationSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> InvalidationSummaryList:
    import capo_cloudfront.types.invalidation_summary

    out: InvalidationSummaryList = []
    for child in el.findall("InvalidationSummary"):
        out.append(capo_cloudfront.types.invalidation_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> InvalidationSummaryList:
    import capo_cloudfront.types.invalidation_summary

    out: InvalidationSummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.invalidation_summary._deserialize_xml(child))
    return out
