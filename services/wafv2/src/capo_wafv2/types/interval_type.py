"""Generated from Smithy shape ``com.amazonaws.wafv2#IntervalType``."""

from typing import Literal, TypeAlias

IntervalType: TypeAlias = Literal[
    "MINUTELY",
    "FIVE_MINUTELY",
    "HOURLY",
    "DAILY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntervalType) -> str:
    return value
