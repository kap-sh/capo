"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContentQualifier``."""

from typing import Literal, TypeAlias

GuardrailContentQualifier: TypeAlias = Literal[
    "grounding_source",
    "query",
    "guard_content",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContentQualifier) -> str:
    return value
