"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ScheduledQueryInsightsMode``."""

from typing import Literal, TypeAlias

ScheduledQueryInsightsMode: TypeAlias = Literal[
    "ENABLED_WITH_RATE_CONTROL",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ScheduledQueryInsightsMode) -> str:
    return value
