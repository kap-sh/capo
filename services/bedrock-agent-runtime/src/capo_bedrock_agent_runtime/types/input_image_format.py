"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InputImageFormat``."""

from typing import Literal, TypeAlias

InputImageFormat: TypeAlias = Literal[
    "png",
    "jpeg",
    "gif",
    "webp",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InputImageFormat) -> str:
    return value
