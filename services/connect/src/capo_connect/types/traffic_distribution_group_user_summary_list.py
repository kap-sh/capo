"""Generated from Smithy shape ``com.amazonaws.connect#TrafficDistributionGroupUserSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.traffic_distribution_group_user_summary

TrafficDistributionGroupUserSummaryList: TypeAlias = list[
    "capo_connect.types.traffic_distribution_group_user_summary.TrafficDistributionGroupUserSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrafficDistributionGroupUserSummaryList:
    import capo_connect.types.traffic_distribution_group_user_summary

    out: TrafficDistributionGroupUserSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.traffic_distribution_group_user_summary._deserialize_json(
                item
            )
        )
    return out
