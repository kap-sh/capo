"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceScanSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_scan_summary

ResourceScanSummaries: TypeAlias = list[
    "capo_cloudformation.types.resource_scan_summary.ResourceScanSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceScanSummaries:
    import capo_cloudformation.types.resource_scan_summary

    out: ResourceScanSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.resource_scan_summary._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ResourceScanSummaries:
    import capo_cloudformation.types.resource_scan_summary

    out: ResourceScanSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.resource_scan_summary._deserialize_query(child)
        )
    return out
