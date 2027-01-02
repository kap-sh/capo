"""Generated from Smithy shape ``com.amazonaws.connect#HistoricalMetricData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.historical_metric
    import capo_connect.types.value


class HistoricalMetricData(TypedDict, closed=True):
    metric: NotRequired["capo_connect.types.historical_metric.HistoricalMetric"]
    """<p>Information about the metric.</p>"""
    value: NotRequired["capo_connect.types.value.Value"]
    """<p>The value of the metric.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HistoricalMetricData:
    out: HistoricalMetricData = {}  # type: ignore[typeddict-item]
    if data.get("Metric") is not None:
        import capo_connect.types.historical_metric

        out["metric"] = capo_connect.types.historical_metric._deserialize_json(
            data["Metric"]
        )
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    return out
