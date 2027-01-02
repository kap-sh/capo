"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeMetricFiltersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.metric_filters
    import capo_cloudwatch_logs.types.next_token


class DescribeMetricFiltersResponse(TypedDict, closed=True):
    metric_filters: NotRequired[
        "capo_cloudwatch_logs.types.metric_filters.MetricFilters"
    ]
    """<p>The metric filters.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMetricFiltersResponse:
    out: DescribeMetricFiltersResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricFilters") is not None:
        import capo_cloudwatch_logs.types.metric_filters

        out["metric_filters"] = (
            capo_cloudwatch_logs.types.metric_filters._deserialize_aws_json_1_1(
                data["metricFilters"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
