"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#WorkloadInsightsTopContributorsRowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.workload_insights_top_contributors_row

WorkloadInsightsTopContributorsRowList: TypeAlias = list[
    "capo_networkflowmonitor.types.workload_insights_top_contributors_row.WorkloadInsightsTopContributorsRow"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkloadInsightsTopContributorsRowList:
    import capo_networkflowmonitor.types.workload_insights_top_contributors_row

    out: WorkloadInsightsTopContributorsRowList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkflowmonitor.types.workload_insights_top_contributors_row._deserialize_json(
                item
            )
        )
    return out
