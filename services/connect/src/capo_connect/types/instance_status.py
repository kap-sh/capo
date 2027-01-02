"""Generated from Smithy shape ``com.amazonaws.connect#InstanceStatus``."""

from typing import Literal, TypeAlias, cast

InstanceStatus: TypeAlias = Literal[
    "CREATION_IN_PROGRESS",
    "ACTIVE",
    "CREATION_FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> InstanceStatus:
    return cast(InstanceStatus, data)
