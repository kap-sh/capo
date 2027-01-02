"""Generated from Smithy shape ``com.amazonaws.deadline#Period``."""

from typing import Literal, TypeAlias

Period: TypeAlias = Literal[
    "HOURLY",
    "DAILY",
    "WEEKLY",
    "MONTHLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Period) -> str:
    return value
