"""Generated from Smithy shape ``com.amazonaws.deadline#UsageStatistic``."""

from typing import Literal, TypeAlias

UsageStatistic: TypeAlias = Literal[
    "SUM",
    "MIN",
    "MAX",
    "AVG",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UsageStatistic) -> str:
    return value
