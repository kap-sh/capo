"""Generated from Smithy shape ``com.amazonaws.xray#TimeSeriesServiceStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.time_series_service_statistics

TimeSeriesServiceStatisticsList: TypeAlias = list[
    "capo_xray.types.time_series_service_statistics.TimeSeriesServiceStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TimeSeriesServiceStatisticsList:
    import capo_xray.types.time_series_service_statistics

    out: TimeSeriesServiceStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_xray.types.time_series_service_statistics._deserialize_json(item)
        )
    return out
