"""Generated from Smithy shape ``com.amazonaws.deadline#StatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.statistics

StatisticsList: TypeAlias = list["capo_deadline.types.statistics.Statistics"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StatisticsList:
    import capo_deadline.types.statistics

    out: StatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.statistics._deserialize_json(item))
    return out
