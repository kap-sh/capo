"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#Coverage``."""

from typing import Literal, TypeAlias

Coverage: TypeAlias = Literal[
    "ENTIRE_ORGANIZATION",
    "MANAGEMENT_ACCOUNT_ONLY",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Coverage) -> str:
    return value
