"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#EfficiencyMetricsByGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.metrics_by_time_list


class EfficiencyMetricsByGroup(TypedDict, closed=True):
    metrics_by_time: NotRequired[
        "capo_cost_optimization_hub.types.metrics_by_time_list.MetricsByTimeList"
    ]
    """<p>A list of time-series data points containing efficiency metrics for this group. Each data point includes an efficiency score, estimated savings, spending, and a timestamp corresponding to the specified granularity. This field is null when efficiency metrics cannot be calculated for the group, in which case the message field provides an explanation.</p>"""
    group: NotRequired["str"]
    """<p>The value of the grouping dimension for this set of metrics. For example, if grouped by account ID, this field contains the account ID. If no grouping is specified, this field is empty.</p>"""
    message: NotRequired["str"]
    """<p>An explanation of why efficiency metrics could not be calculated for this group when the metricsByTime field is null. Common reasons include insufficient or inconclusive cost and usage data during the specified time period. This field is null or empty when metrics are successfully calculated.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EfficiencyMetricsByGroup:
    out: EfficiencyMetricsByGroup = {}  # type: ignore[typeddict-item]
    if data.get("metricsByTime") is not None:
        import capo_cost_optimization_hub.types.metrics_by_time_list

        out["metrics_by_time"] = (
            capo_cost_optimization_hub.types.metrics_by_time_list._deserialize_aws_json_1_0(
                data["metricsByTime"]
            )
        )
    if data.get("group") is not None:
        out["group"] = data["group"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
