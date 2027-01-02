"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#MetricFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.metric_filter

MetricFilters: TypeAlias = list["capo_cloudwatch_logs.types.metric_filter.MetricFilter"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetricFilters:
    import capo_cloudwatch_logs.types.metric_filter

    out: MetricFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.metric_filter._deserialize_aws_json_1_1(item)
        )
    return out
