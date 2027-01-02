"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#VideoAspectRatio``."""

from typing import Literal, TypeAlias, cast

VideoAspectRatio: TypeAlias = Literal[
    "AUTO",
    "VIDEO",
    "SQUARE",
    "PORTRAIT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VideoAspectRatio) -> str:
    return value


def _deserialize_json(data: str) -> VideoAspectRatio:
    return cast(VideoAspectRatio, data)
