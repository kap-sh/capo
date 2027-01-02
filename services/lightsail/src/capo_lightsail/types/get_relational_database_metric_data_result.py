"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseMetricDataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.metric_datapoint_list
    import capo_lightsail.types.relational_database_metric_name


class GetRelationalDatabaseMetricDataResult(TypedDict, closed=True):
    metric_name: NotRequired[
        "capo_lightsail.types.relational_database_metric_name.RelationalDatabaseMetricName"
    ]
    """<p>The name of the metric returned.</p>"""
    metric_data: NotRequired[
        "capo_lightsail.types.metric_datapoint_list.MetricDatapointList"
    ]
    """<p>An array of objects that describe the metric data returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseMetricDataResult:
    out: GetRelationalDatabaseMetricDataResult = {}  # type: ignore[typeddict-item]
    if data.get("metricName") is not None:
        import capo_lightsail.types.relational_database_metric_name

        out["metric_name"] = (
            capo_lightsail.types.relational_database_metric_name._deserialize_aws_json_1_1(
                data["metricName"]
            )
        )
    if data.get("metricData") is not None:
        import capo_lightsail.types.metric_datapoint_list

        out["metric_data"] = (
            capo_lightsail.types.metric_datapoint_list._deserialize_aws_json_1_1(
                data["metricData"]
            )
        )
    return out
