"""Generated from Smithy shape ``com.amazonaws.guardduty#GroupByType``."""

from typing import Literal, TypeAlias

GroupByType: TypeAlias = Literal[
    "ACCOUNT",
    "DATE",
    "FINDING_TYPE",
    "RESOURCE",
    "SEVERITY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupByType) -> str:
    return value
