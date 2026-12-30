"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceMediaStreamType``."""

from typing import Literal, TypeAlias, cast

SourceMediaStreamType: TypeAlias = Literal[
    "VIDEO",
    "AUDIO",
    "DATA",
    "UNKNOWN",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> SourceMediaStreamType:
    return cast(SourceMediaStreamType, data)
