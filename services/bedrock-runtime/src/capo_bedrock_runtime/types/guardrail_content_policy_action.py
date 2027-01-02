"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContentPolicyAction``."""

from typing import Literal, TypeAlias, cast

GuardrailContentPolicyAction: TypeAlias = Literal[
    "BLOCKED",
    "NONE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GuardrailContentPolicyAction:
    return cast(GuardrailContentPolicyAction, data)
