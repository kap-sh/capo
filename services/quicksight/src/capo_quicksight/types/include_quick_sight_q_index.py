"""Generated from Smithy shape ``com.amazonaws.quicksight#IncludeQuickSightQIndex``."""

from typing import Literal, TypeAlias

IncludeQuickSightQIndex: TypeAlias = Literal[
    "INCLUDE",
    "EXCLUDE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IncludeQuickSightQIndex) -> str:
    return value
