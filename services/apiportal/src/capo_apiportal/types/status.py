"""Generated from Smithy shape ``com.amazonaws.apiportal#Status``."""

from typing import Literal, TypeAlias, cast

Status: TypeAlias = Literal[
    "AVAILABLE",
    "IN_PROGRESS",
    "FAILED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> Status:
    return cast(Status, data)
