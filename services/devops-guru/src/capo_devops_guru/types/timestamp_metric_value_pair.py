"""Generated from Smithy shape ``com.amazonaws.devopsguru#TimestampMetricValuePair``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.metric_value
    import capo_devops_guru.types.timestamp


class TimestampMetricValuePair(TypedDict, closed=True):
    timestamp: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p>A <code>Timestamp</code> that specifies the time the event occurred. </p>"""
    metric_value: NotRequired["capo_devops_guru.types.metric_value.MetricValue"]
    """<p>Value of the anomalous metric data point at respective Timestamp.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TimestampMetricValuePair:
    out: TimestampMetricValuePair = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        import capo_devops_guru.types.timestamp

        out["timestamp"] = capo_devops_guru.types.timestamp._deserialize_json(
            data["Timestamp"]
        )
    if data.get("MetricValue") is not None:
        out["metric_value"] = float(data["MetricValue"])
    return out
