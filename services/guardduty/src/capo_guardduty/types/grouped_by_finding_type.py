"""Generated from Smithy shape ``com.amazonaws.guardduty#GroupedByFindingType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.finding_type_statistics

GroupedByFindingType: TypeAlias = list[
    "capo_guardduty.types.finding_type_statistics.FindingTypeStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupedByFindingType:
    import capo_guardduty.types.finding_type_statistics

    out: GroupedByFindingType = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.finding_type_statistics._deserialize_json(item))
    return out
