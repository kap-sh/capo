"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#SuppressionType``."""

from typing import Literal, TypeAlias

SuppressionType: TypeAlias = Literal[
    "LIMITED",
    "INFINITE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SuppressionType) -> str:
    return value
