"""Generated from Smithy shape ``com.amazonaws.guardduty#AdditionalSequenceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.finding_type

AdditionalSequenceTypes: TypeAlias = list[
    "capo_guardduty.types.finding_type.FindingType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdditionalSequenceTypes:
    return [item for item in data if item is not None]
