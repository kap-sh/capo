"""Generated from Smithy shape ``com.amazonaws.deadline#UsageType``."""

from typing import Literal, TypeAlias, cast

UsageType: TypeAlias = Literal[
    "COMPUTE",
    "LICENSE",
    "PERSISTENT_VOLUME",
    "COMPUTE_IDLE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> UsageType:
    return cast(UsageType, data)
