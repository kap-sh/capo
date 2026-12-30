"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#Format``."""

from typing import Literal, TypeAlias

Format: TypeAlias = Literal[
    "JPEG",
    "PNG",
]


# --- restJson1 ser/de ---
def serialize_json(value: Format) -> str:
    return value
