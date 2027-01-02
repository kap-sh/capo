"""Generated from Smithy shape ``com.amazonaws.forecast#MetricResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.double
    import capo_forecast.types.metric_name


class MetricResult(TypedDict, closed=True):
    metric_name: NotRequired["capo_forecast.types.metric_name.MetricName"]
    """<p>The name of the metric.</p>"""
    metric_value: NotRequired["capo_forecast.types.double.Double"]
    """<p>The value for the metric.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricResult:
    out: MetricResult = {}  # type: ignore[typeddict-item]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("MetricValue") is not None:
        out["metric_value"] = float(data["MetricValue"])
    return out
