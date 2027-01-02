"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#ResourceType``."""

from typing import Literal, TypeAlias

ResourceType: TypeAlias = Literal[
    "OPPORTUNITY",
    "BENEFIT_ALLOCATION",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceType) -> str:
    return value
