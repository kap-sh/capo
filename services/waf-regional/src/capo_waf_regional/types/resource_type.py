"""Generated from Smithy shape ``com.amazonaws.wafregional#ResourceType``."""

from typing import Literal, TypeAlias

ResourceType: TypeAlias = Literal[
    "APPLICATION_LOAD_BALANCER",
    "API_GATEWAY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceType) -> str:
    return value
