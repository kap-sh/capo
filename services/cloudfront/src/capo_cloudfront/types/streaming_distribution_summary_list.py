"""Generated from Smithy shape ``com.amazonaws.cloudfront#StreamingDistributionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution_summary

StreamingDistributionSummaryList: TypeAlias = list[
    "capo_cloudfront.types.streaming_distribution_summary.StreamingDistributionSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> StreamingDistributionSummaryList:
    import capo_cloudfront.types.streaming_distribution_summary

    out: StreamingDistributionSummaryList = []
    for child in el.findall("StreamingDistributionSummary"):
        out.append(
            capo_cloudfront.types.streaming_distribution_summary._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> StreamingDistributionSummaryList:
    import capo_cloudfront.types.streaming_distribution_summary

    out: StreamingDistributionSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.streaming_distribution_summary._deserialize_xml(child)
        )
    return out
