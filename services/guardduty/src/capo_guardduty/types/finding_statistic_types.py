"""Generated from Smithy shape ``com.amazonaws.guardduty#FindingStatisticTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.finding_statistic_type

FindingStatisticTypes: TypeAlias = list[
    "capo_guardduty.types.finding_statistic_type.FindingStatisticType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FindingStatisticTypes) -> list:
    import capo_guardduty.types.finding_statistic_type

    out: list = []
    for item in value:
        out.append(capo_guardduty.types.finding_statistic_type._serialize_json(item))
    return out
