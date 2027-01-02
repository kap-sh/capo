"""Generated from Smithy shape ``com.amazonaws.guardduty#ResourceType``."""

from typing import Literal, TypeAlias, cast

ResourceType: TypeAlias = Literal[
    "EKS",
    "ECS",
    "EC2",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ResourceType:
    return cast(ResourceType, data)
