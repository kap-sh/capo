"""Generated from Smithy shape ``com.amazonaws.freetier#Dimension``."""

from typing import Literal, TypeAlias

Dimension: TypeAlias = Literal[
    "SERVICE",
    "OPERATION",
    "USAGE_TYPE",
    "REGION",
    "FREE_TIER_TYPE",
    "DESCRIPTION",
    "USAGE_PERCENTAGE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Dimension) -> str:
    return value
