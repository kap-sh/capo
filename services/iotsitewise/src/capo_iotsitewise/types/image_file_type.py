"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ImageFileType``."""

from typing import Literal, TypeAlias

ImageFileType: TypeAlias = Literal["PNG",]


# --- restJson1 ser/de ---
def serialize_json(value: ImageFileType) -> str:
    return value
