"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsInterval``."""

from typing import Literal, TypeAlias

AnalyticsInterval: TypeAlias = Literal[
    "OneHour",
    "OneDay",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsInterval) -> str:
    return value
