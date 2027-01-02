"""Generated from Smithy shape ``com.amazonaws.timestreamquery#QueryInsightsMode``."""

from typing import Literal, TypeAlias

QueryInsightsMode: TypeAlias = Literal[
    "ENABLED_WITH_RATE_CONTROL",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: QueryInsightsMode) -> str:
    return value
