"""Generated from Smithy shape ``com.amazonaws.connect#HistoricalMetricDataCollections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.historical_metric_data

HistoricalMetricDataCollections: TypeAlias = list[
    "capo_connect.types.historical_metric_data.HistoricalMetricData"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HistoricalMetricDataCollections:
    import capo_connect.types.historical_metric_data

    out: HistoricalMetricDataCollections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.historical_metric_data._deserialize_json(item))
    return out
