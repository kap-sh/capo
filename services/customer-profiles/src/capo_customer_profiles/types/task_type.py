"""Generated from Smithy shape ``com.amazonaws.customerprofiles#TaskType``."""

from typing import Literal, TypeAlias

TaskType: TypeAlias = Literal[
    "Arithmetic",
    "Filter",
    "Map",
    "Mask",
    "Merge",
    "Truncate",
    "Validate",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskType) -> str:
    return value
