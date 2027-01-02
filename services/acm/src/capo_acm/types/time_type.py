"""Generated from Smithy shape ``com.amazonaws.acm#TimeType``."""

from typing import Literal, TypeAlias

TimeType: TypeAlias = Literal[
    "MINUTES",
    "HOURS",
    "DAYS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeType) -> str:
    return value
