"""Generated from Smithy shape ``com.amazonaws.wafv2#Platform``."""

from typing import Literal, TypeAlias

Platform: TypeAlias = Literal[
    "IOS",
    "ANDROID",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Platform) -> str:
    return value
