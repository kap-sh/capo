"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BackendStatus``."""

from typing import Literal, TypeAlias, cast

BackendStatus: TypeAlias = Literal[
    "READY",
    "CREATING",
    "DELETING",
    "PAUSING",
    "PAUSED",
    "RESUMING",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> BackendStatus:
    return cast(BackendStatus, data)
