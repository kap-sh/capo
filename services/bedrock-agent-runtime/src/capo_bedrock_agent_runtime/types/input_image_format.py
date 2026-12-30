"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InputImageFormat``."""

from typing import Literal, TypeAlias

InputImageFormat: TypeAlias = Literal[
    "png",
    "jpeg",
    "gif",
    "webp",
]


# --- restJson1 ser/de ---
def serialize_json(value: InputImageFormat) -> str:
    return value
