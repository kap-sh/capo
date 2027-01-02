"""Generated from Smithy shape ``com.amazonaws.ssm#NodeAttributeName``."""

from typing import Literal, TypeAlias

NodeAttributeName: TypeAlias = Literal[
    "AgentVersion",
    "PlatformName",
    "PlatformType",
    "PlatformVersion",
    "Region",
    "ResourceType",
    "SourceType",
    "AvailabilityZone",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NodeAttributeName) -> str:
    return value
