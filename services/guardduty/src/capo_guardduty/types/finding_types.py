"""Generated from Smithy shape ``com.amazonaws.guardduty#FindingTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.finding_type

FindingTypes: TypeAlias = list["capo_guardduty.types.finding_type.FindingType"]


# --- restJson1 ser/de ---
def _serialize_json(value: FindingTypes) -> list:
    return list(value)
