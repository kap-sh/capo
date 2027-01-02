"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingIntervalUnit``."""

from typing import Literal, TypeAlias

SizingIntervalUnit: TypeAlias = Literal[
    "HOURS",
    "DAYS",
    "WEEKS",
    "MONTHS",
    "YEARS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SizingIntervalUnit) -> str:
    return value
