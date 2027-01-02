"""Generated from Smithy shape ``com.amazonaws.rbin#ResourceType``."""

from typing import Literal, TypeAlias, cast

ResourceType: TypeAlias = Literal[
    "EBS_SNAPSHOT",
    "EC2_IMAGE",
    "EBS_VOLUME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceType) -> str:
    return value


def _deserialize_json(data: str) -> ResourceType:
    return cast(ResourceType, data)
