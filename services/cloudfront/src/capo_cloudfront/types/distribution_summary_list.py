"""Generated from Smithy shape ``com.amazonaws.cloudfront#DistributionSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_summary

DistributionSummaryList: TypeAlias = list[
    "capo_cloudfront.types.distribution_summary.DistributionSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DistributionSummaryList:
    import capo_cloudfront.types.distribution_summary

    out: DistributionSummaryList = []
    for child in el.findall("DistributionSummary"):
        out.append(capo_cloudfront.types.distribution_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DistributionSummaryList:
    import capo_cloudfront.types.distribution_summary

    out: DistributionSummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.distribution_summary._deserialize_xml(child))
    return out


def _redact_sensitive(value: DistributionSummaryList) -> list[Any]:
    import capo_cloudfront.types.distribution_summary

    return [
        capo_cloudfront.types.distribution_summary._redact_sensitive(item)
        for item in value
    ]
