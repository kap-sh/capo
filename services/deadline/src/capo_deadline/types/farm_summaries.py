"""Generated from Smithy shape ``com.amazonaws.deadline#FarmSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.farm_summary

FarmSummaries: TypeAlias = list["capo_deadline.types.farm_summary.FarmSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FarmSummaries:
    import capo_deadline.types.farm_summary

    out: FarmSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.farm_summary.deserialize_json(item))
    return out
