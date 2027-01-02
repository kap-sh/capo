"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfUsageStatisticsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.usage_statistics_filter

__listOfUsageStatisticsFilter: TypeAlias = list[
    "capo_macie2.types.usage_statistics_filter.UsageStatisticsFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfUsageStatisticsFilter) -> list:
    import capo_macie2.types.usage_statistics_filter

    out: list = []
    for item in value:
        out.append(capo_macie2.types.usage_statistics_filter._serialize_json(item))
    return out
