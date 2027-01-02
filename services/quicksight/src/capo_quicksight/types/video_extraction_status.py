"""Generated from Smithy shape ``com.amazonaws.quicksight#VideoExtractionStatus``."""

from typing import Literal, TypeAlias, cast

VideoExtractionStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VideoExtractionStatus) -> str:
    return value


def _deserialize_json(data: str) -> VideoExtractionStatus:
    return cast(VideoExtractionStatus, data)
