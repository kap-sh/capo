"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailImageFormat``."""

from typing import Literal, TypeAlias

GuardrailImageFormat: TypeAlias = Literal[
    "png",
    "jpeg",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailImageFormat) -> str:
    return value
