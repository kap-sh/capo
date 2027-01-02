"""Generated from Smithy shape ``com.amazonaws.wafv2#Scope``."""

from typing import Literal, TypeAlias

Scope: TypeAlias = Literal[
    "CLOUDFRONT",
    "REGIONAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Scope) -> str:
    return value
