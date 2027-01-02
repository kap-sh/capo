"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#WorkloadInsightsTopContributorsDataPoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.workload_insights_top_contributors_data_point

WorkloadInsightsTopContributorsDataPoints: TypeAlias = list[
    "capo_networkflowmonitor.types.workload_insights_top_contributors_data_point.WorkloadInsightsTopContributorsDataPoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkloadInsightsTopContributorsDataPoints:
    import capo_networkflowmonitor.types.workload_insights_top_contributors_data_point

    out: WorkloadInsightsTopContributorsDataPoints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkflowmonitor.types.workload_insights_top_contributors_data_point._deserialize_json(
                item
            )
        )
    return out
