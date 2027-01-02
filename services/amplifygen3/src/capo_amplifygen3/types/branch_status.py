"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchStatus``."""

from typing import Literal, TypeAlias, cast

BranchStatus: TypeAlias = Literal[
    "READY",
    "CREATING",
    "DELETING",
    "FAILED_TO_CREATE",
    "PAUSING",
    "PAUSED",
    "RESUMING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> BranchStatus:
    return cast(BranchStatus, data)
