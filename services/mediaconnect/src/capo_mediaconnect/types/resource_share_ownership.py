"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ResourceShareOwnership``."""

from typing import Literal, TypeAlias, cast

ResourceShareOwnership: TypeAlias = Literal[
    "OWNED",
    "CONSUMED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ResourceShareOwnership:
    return cast(ResourceShareOwnership, data)
