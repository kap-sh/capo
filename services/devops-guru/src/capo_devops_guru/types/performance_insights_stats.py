"""Generated from Smithy shape ``com.amazonaws.devopsguru#PerformanceInsightsStats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.performance_insights_stat

PerformanceInsightsStats: TypeAlias = list[
    "capo_devops_guru.types.performance_insights_stat.PerformanceInsightsStat"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PerformanceInsightsStats:
    import capo_devops_guru.types.performance_insights_stat

    out: PerformanceInsightsStats = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.performance_insights_stat._deserialize_json(item)
        )
    return out
