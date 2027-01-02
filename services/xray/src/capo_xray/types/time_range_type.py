"""Generated from Smithy shape ``com.amazonaws.xray#TimeRangeType``."""

from typing import Literal, TypeAlias

TimeRangeType: TypeAlias = Literal[
    "TraceId",
    "Event",
    "Service",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TimeRangeType) -> str:
    return value
