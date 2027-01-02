"""Generated from Smithy shape ``com.amazonaws.devopsguru#PerformanceInsightsMetricsDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.performance_insights_metrics_detail

PerformanceInsightsMetricsDetails: TypeAlias = list[
    "capo_devops_guru.types.performance_insights_metrics_detail.PerformanceInsightsMetricsDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PerformanceInsightsMetricsDetails:
    import capo_devops_guru.types.performance_insights_metrics_detail

    out: PerformanceInsightsMetricsDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.performance_insights_metrics_detail._deserialize_json(
                item
            )
        )
    return out
