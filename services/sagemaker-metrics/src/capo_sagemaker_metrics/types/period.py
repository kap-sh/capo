"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#Period``."""

from typing import Literal, TypeAlias

Period: TypeAlias = Literal[
    "OneMinute",
    "FiveMinute",
    "OneHour",
    "IterationNumber",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Period) -> str:
    return value
