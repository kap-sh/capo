"""Generated from Smithy shape ``com.amazonaws.opensearch#ScheduleAt``."""

from typing import Literal, TypeAlias

ScheduleAt: TypeAlias = Literal[
    "NOW",
    "TIMESTAMP",
    "OFF_PEAK_WINDOW",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleAt) -> str:
    return value
