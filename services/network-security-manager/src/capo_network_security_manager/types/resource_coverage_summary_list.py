"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ResourceCoverageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.resource_coverage_summary

ResourceCoverageSummaryList: TypeAlias = list[
    "capo_network_security_manager.types.resource_coverage_summary.ResourceCoverageSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceCoverageSummaryList:
    import capo_network_security_manager.types.resource_coverage_summary

    out: ResourceCoverageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.resource_coverage_summary._deserialize_json(
                item
            )
        )
    return out
