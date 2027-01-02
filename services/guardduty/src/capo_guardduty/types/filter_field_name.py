"""Generated from Smithy shape ``com.amazonaws.guardduty#FilterFieldName``."""

from typing import Literal, TypeAlias

FilterFieldName: TypeAlias = Literal[
    "name",
    "description",
    "dataSource",
    "severity",
    "tactic",
    "technique",
    "service",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterFieldName) -> str:
    return value
