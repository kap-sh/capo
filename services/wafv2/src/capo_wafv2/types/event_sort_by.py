"""Generated from Smithy shape ``com.amazonaws.wafv2#EventSortBy``."""

from typing import Literal, TypeAlias

EventSortBy: TypeAlias = Literal[
    "START_TIME",
    "END_TIME",
    "CONFIDENCE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventSortBy) -> str:
    return value
