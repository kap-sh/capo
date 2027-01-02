"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContentSource``."""

from typing import Literal, TypeAlias

GuardrailContentSource: TypeAlias = Literal[
    "INPUT",
    "OUTPUT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContentSource) -> str:
    return value
