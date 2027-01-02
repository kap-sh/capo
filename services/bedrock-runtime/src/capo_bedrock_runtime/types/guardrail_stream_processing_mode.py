"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailStreamProcessingMode``."""

from typing import Literal, TypeAlias

GuardrailStreamProcessingMode: TypeAlias = Literal[
    "sync",
    "async",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailStreamProcessingMode) -> str:
    return value
