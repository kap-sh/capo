"""Generated from Smithy shape ``com.amazonaws.sagemaker#MetricData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.float
    import capo_sagemaker.types.metric_name
    import capo_sagemaker.types.timestamp


class MetricData(TypedDict, closed=True):
    metric_name: NotRequired["capo_sagemaker.types.metric_name.MetricName"]
    """<p>The name of the metric.</p>"""
    value: NotRequired["capo_sagemaker.types.float.Float"]
    """<p>The value of the metric.</p>"""
    timestamp: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the algorithm emitted the metric.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricData:
    out: MetricData = {}  # type: ignore[typeddict-item]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    if data.get("Timestamp") is not None:
        import capo_sagemaker.types.timestamp

        out["timestamp"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["Timestamp"]
        )
    return out
