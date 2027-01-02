"""Generated from Smithy shape ``com.amazonaws.inspector2#FindingArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.finding_arn

FindingArns: TypeAlias = list["capo_inspector2.types.finding_arn.FindingArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: FindingArns) -> list:
    return list(value)
