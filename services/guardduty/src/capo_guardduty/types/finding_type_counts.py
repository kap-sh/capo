"""Generated from Smithy shape ``com.amazonaws.guardduty#FindingTypeCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.finding_type_count

FindingTypeCounts: TypeAlias = list[
    "capo_guardduty.types.finding_type_count.FindingTypeCount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingTypeCounts:
    import capo_guardduty.types.finding_type_count

    out: FindingTypeCounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.finding_type_count._deserialize_json(item))
    return out
