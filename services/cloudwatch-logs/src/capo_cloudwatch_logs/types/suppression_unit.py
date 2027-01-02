"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#SuppressionUnit``."""

from typing import Literal, TypeAlias

SuppressionUnit: TypeAlias = Literal[
    "SECONDS",
    "MINUTES",
    "HOURS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SuppressionUnit) -> str:
    return value
