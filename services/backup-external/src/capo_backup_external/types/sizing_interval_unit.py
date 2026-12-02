"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingIntervalUnit``."""

from typing import Literal, TypeAlias, cast

SizingIntervalUnit: TypeAlias = Literal[
    "HOURS",
    "DAYS",
    "WEEKS",
    "MONTHS",
    "YEARS",
]


# --- restJson1 ser/de ---
def serialize_json(value: SizingIntervalUnit) -> str:
    return value


def deserialize_json(data: str) -> SizingIntervalUnit:
    return cast(SizingIntervalUnit, data)
