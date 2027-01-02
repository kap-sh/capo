"""Generated from Smithy shape ``com.amazonaws.guardduty#GroupedByDate``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.date_statistics

GroupedByDate: TypeAlias = list["capo_guardduty.types.date_statistics.DateStatistics"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupedByDate:
    import capo_guardduty.types.date_statistics

    out: GroupedByDate = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.date_statistics._deserialize_json(item))
    return out
