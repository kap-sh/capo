"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetStatus``."""

from typing import Literal, TypeAlias, cast

ResourceTargetStatus: TypeAlias = Literal[
    "AVAILABLE",
    "UNAVAILABLE",
    "NOT_FOUND",
    "DELETING",
    "MIGRATING",
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceTargetStatus) -> str:
    return value


def deserialize_json(data: str) -> ResourceTargetStatus:
    return cast(ResourceTargetStatus, data)
