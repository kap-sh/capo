"""Generated from Smithy shape ``com.amazonaws.costexplorer#Granularity``."""

from typing import Literal, TypeAlias

Granularity: TypeAlias = Literal[
    "DAILY",
    "MONTHLY",
    "HOURLY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Granularity) -> str:
    return value
