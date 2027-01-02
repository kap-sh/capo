"""Generated from Smithy shape ``com.amazonaws.outposts#ResourceType``."""

from typing import Literal, TypeAlias, cast

ResourceType: TypeAlias = Literal[
    "OUTPOST",
    "ORDER",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ResourceType:
    return cast(ResourceType, data)
