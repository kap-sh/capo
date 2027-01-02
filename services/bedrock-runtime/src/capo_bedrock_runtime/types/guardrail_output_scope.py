"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailOutputScope``."""

from typing import Literal, TypeAlias

GuardrailOutputScope: TypeAlias = Literal[
    "INTERVENTIONS",
    "FULL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailOutputScope) -> str:
    return value
