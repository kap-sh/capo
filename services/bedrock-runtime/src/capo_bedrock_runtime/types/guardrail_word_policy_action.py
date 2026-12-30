"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailWordPolicyAction``."""

from typing import Literal, TypeAlias, cast

GuardrailWordPolicyAction: TypeAlias = Literal[
    "BLOCKED",
    "NONE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> GuardrailWordPolicyAction:
    return cast(GuardrailWordPolicyAction, data)
