"""Generated from Smithy shape ``com.amazonaws.connect#HistoricalMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.historical_metric

HistoricalMetrics: TypeAlias = list[
    "capo_connect.types.historical_metric.HistoricalMetric"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HistoricalMetrics) -> list:
    import capo_connect.types.historical_metric

    out: list = []
    for item in value:
        out.append(capo_connect.types.historical_metric._serialize_json(item))
    return out
