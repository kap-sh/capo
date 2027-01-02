"""Generated from Smithy shape ``com.amazonaws.deadline#UsageStatistics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.usage_statistic

UsageStatistics: TypeAlias = list["capo_deadline.types.usage_statistic.UsageStatistic"]


# --- restJson1 ser/de ---
def _serialize_json(value: UsageStatistics) -> list:
    import capo_deadline.types.usage_statistic

    out: list = []
    for item in value:
        out.append(capo_deadline.types.usage_statistic._serialize_json(item))
    return out
