"""Generated from Smithy shape ``com.amazonaws.guardduty#GroupedBySeverity``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.severity_statistics

GroupedBySeverity: TypeAlias = list[
    "capo_guardduty.types.severity_statistics.SeverityStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupedBySeverity:
    import capo_guardduty.types.severity_statistics

    out: GroupedBySeverity = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.severity_statistics._deserialize_json(item))
    return out
