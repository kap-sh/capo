"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#MetricQueryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_metrics.types.message
    import capo_sagemaker_metrics.types.metric_query_result_status
    import capo_sagemaker_metrics.types.metric_values
    import capo_sagemaker_metrics.types.x_axis_values


class MetricQueryResult(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker_metrics.types.metric_query_result_status.MetricQueryResultStatus"
    ]
    """<p>The status of the metric query.</p>"""
    message: NotRequired["capo_sagemaker_metrics.types.message.Message"]
    """<p>A message describing the status of the metric query.</p>"""
    x_axis_values: NotRequired["capo_sagemaker_metrics.types.x_axis_values.XAxisValues"]
    """<p>The values for the x-axis of the metrics.</p>"""
    metric_values: NotRequired[
        "capo_sagemaker_metrics.types.metric_values.MetricValues"
    ]
    """<p>The metric values retrieved by the query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetricQueryResult:
    out: MetricQueryResult = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker_metrics.types.metric_query_result_status

        out["status"] = (
            capo_sagemaker_metrics.types.metric_query_result_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("XAxisValues") is not None:
        import capo_sagemaker_metrics.types.x_axis_values

        out["x_axis_values"] = (
            capo_sagemaker_metrics.types.x_axis_values._deserialize_json(
                data["XAxisValues"]
            )
        )
    if data.get("MetricValues") is not None:
        import capo_sagemaker_metrics.types.metric_values

        out["metric_values"] = (
            capo_sagemaker_metrics.types.metric_values._deserialize_json(
                data["MetricValues"]
            )
        )
    return out
