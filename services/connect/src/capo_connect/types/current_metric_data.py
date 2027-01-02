"""Generated from Smithy shape ``com.amazonaws.connect#CurrentMetricData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.current_metric
    import capo_connect.types.value


class CurrentMetricData(TypedDict, closed=True):
    metric: NotRequired["capo_connect.types.current_metric.CurrentMetric"]
    """<p>Information about the metric.</p>"""
    value: NotRequired["capo_connect.types.value.Value"]
    """<p>The value of the metric.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CurrentMetricData:
    out: CurrentMetricData = {}  # type: ignore[typeddict-item]
    if data.get("Metric") is not None:
        import capo_connect.types.current_metric

        out["metric"] = capo_connect.types.current_metric._deserialize_json(
            data["Metric"]
        )
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    return out
