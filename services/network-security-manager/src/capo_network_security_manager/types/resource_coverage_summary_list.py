"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ResourceCoverageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.resource_coverage_summary

ResourceCoverageSummaryList: TypeAlias = list[
    "capo_network_security_manager.types.resource_coverage_summary.ResourceCoverageSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceCoverageSummaryList) -> list:
    import capo_network_security_manager.types.resource_coverage_summary

    out: list = []
    for item in value:
        out.append(
            capo_network_security_manager.types.resource_coverage_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> ResourceCoverageSummaryList:
    import capo_network_security_manager.types.resource_coverage_summary

    out: ResourceCoverageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.resource_coverage_summary.deserialize_json(
                item
            )
        )
    return out
