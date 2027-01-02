"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailTrace``."""

from typing import Literal, TypeAlias

GuardrailTrace: TypeAlias = Literal[
    "enabled",
    "disabled",
    "enabled_full",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailTrace) -> str:
    return value
