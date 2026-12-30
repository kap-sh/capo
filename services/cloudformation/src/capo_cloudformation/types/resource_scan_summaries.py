"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceScanSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_scan_summary

ResourceScanSummaries: TypeAlias = list[
    "capo_cloudformation.types.resource_scan_summary.ResourceScanSummary"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> ResourceScanSummaries:
    import capo_cloudformation.types.resource_scan_summary

    out: ResourceScanSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.resource_scan_summary.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> ResourceScanSummaries:
    import capo_cloudformation.types.resource_scan_summary

    out: ResourceScanSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.resource_scan_summary.deserialize_query(child)
        )
    return out
