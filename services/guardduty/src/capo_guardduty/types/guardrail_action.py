"""Generated from Smithy shape ``com.amazonaws.guardduty#GuardrailAction``."""

from typing import Literal, TypeAlias, cast

GuardrailAction: TypeAlias = Literal[
    "GUARDRAIL_INTERVENED",
    "NONE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GuardrailAction:
    return cast(GuardrailAction, data)
