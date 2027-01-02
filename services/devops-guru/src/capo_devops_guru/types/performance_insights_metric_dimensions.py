"""Generated from Smithy shape ``com.amazonaws.devopsguru#PerformanceInsightsMetricDimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.performance_insights_metric_dimension

PerformanceInsightsMetricDimensions: TypeAlias = list[
    "capo_devops_guru.types.performance_insights_metric_dimension.PerformanceInsightsMetricDimension"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PerformanceInsightsMetricDimensions:
    return [item for item in data if item is not None]
