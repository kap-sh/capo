"""Generated from Smithy shape ``com.amazonaws.connect#TrafficDistributionGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.traffic_distribution_group_summary

TrafficDistributionGroupSummaryList: TypeAlias = list[
    "capo_connect.types.traffic_distribution_group_summary.TrafficDistributionGroupSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TrafficDistributionGroupSummaryList:
    import capo_connect.types.traffic_distribution_group_summary

    out: TrafficDistributionGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.traffic_distribution_group_summary.deserialize_json(item)
        )
    return out
