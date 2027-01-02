"""Generated from Smithy shape ``com.amazonaws.iotsitewise#TimeSeriesSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.time_series_summary

TimeSeriesSummaries: TypeAlias = list[
    "capo_iotsitewise.types.time_series_summary.TimeSeriesSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TimeSeriesSummaries:
    import capo_iotsitewise.types.time_series_summary

    out: TimeSeriesSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.time_series_summary._deserialize_json(item))
    return out
