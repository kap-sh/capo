"""Generated from Smithy shape ``com.amazonaws.connect#MediaStreamType``."""

from typing import Literal, TypeAlias, cast

MediaStreamType: TypeAlias = Literal[
    "AUDIO",
    "VIDEO",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> MediaStreamType:
    return cast(MediaStreamType, data)
