"""Generated from Smithy shape ``com.amazonaws.iot#DescribeCustomMetricResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.custom_metric_arn
    import capo_iot.types.custom_metric_display_name
    import capo_iot.types.custom_metric_type
    import capo_iot.types.metric_name
    import capo_iot.types.timestamp


class DescribeCustomMetricResponse(TypedDict, closed=True):
    metric_name: NotRequired["capo_iot.types.metric_name.MetricName"]
    """<p> The name of the custom metric. </p>"""
    metric_arn: NotRequired["capo_iot.types.custom_metric_arn.CustomMetricArn"]
    """<p> The Amazon Resource Number (ARN) of the custom metric. </p>"""
    metric_type: NotRequired["capo_iot.types.custom_metric_type.CustomMetricType"]
    """<p> The type of the custom metric. </p> <important> <p>The type <code>number</code> only takes a single metric value as an input, but while submitting the metrics value in the DeviceMetrics report, it must be passed as an array with a single value.</p> </important>"""
    display_name: NotRequired[
        "capo_iot.types.custom_metric_display_name.CustomMetricDisplayName"
    ]
    """<p> Field represents a friendly name in the console for the custom metric; doesn't have to be unique. Don't use this name as the metric identifier in the device metric report. Can be updated. </p>"""
    creation_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p> The creation date of the custom metric in milliseconds since epoch. </p>"""
    last_modified_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p> The time the custom metric was last modified in milliseconds since epoch. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCustomMetricResponse:
    out: DescribeCustomMetricResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    if data.get("metricArn") is not None:
        out["metric_arn"] = data["metricArn"]
    if data.get("metricType") is not None:
        import capo_iot.types.custom_metric_type

        out["metric_type"] = capo_iot.types.custom_metric_type._deserialize_json(
            data["metricType"]
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("creationDate") is not None:
        import capo_iot.types.timestamp

        out["creation_date"] = capo_iot.types.timestamp._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.timestamp

        out["last_modified_date"] = capo_iot.types.timestamp._deserialize_json(
            data["lastModifiedDate"]
        )
    return out
