"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceType``."""

from typing import Literal, TypeAlias, cast

SourceType: TypeAlias = Literal[
    "OWNED",
    "ENTITLED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SourceType:
    return cast(SourceType, data)
