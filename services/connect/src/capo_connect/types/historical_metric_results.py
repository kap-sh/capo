"""Generated from Smithy shape ``com.amazonaws.connect#HistoricalMetricResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.historical_metric_result

HistoricalMetricResults: TypeAlias = list[
    "capo_connect.types.historical_metric_result.HistoricalMetricResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HistoricalMetricResults:
    import capo_connect.types.historical_metric_result

    out: HistoricalMetricResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.historical_metric_result._deserialize_json(item))
    return out
