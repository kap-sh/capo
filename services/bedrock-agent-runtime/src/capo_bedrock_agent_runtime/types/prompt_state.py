"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#PromptState``."""

from typing import Literal, TypeAlias

PromptState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PromptState) -> str:
    return value
