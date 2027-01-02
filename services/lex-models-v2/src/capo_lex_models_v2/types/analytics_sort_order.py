"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSortOrder``."""

from typing import Literal, TypeAlias

AnalyticsSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsSortOrder) -> str:
    return value
