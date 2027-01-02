"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailSensitiveInformationPolicyAction``."""

from typing import Literal, TypeAlias, cast

GuardrailSensitiveInformationPolicyAction: TypeAlias = Literal[
    "BLOCKED",
    "ANONYMIZED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GuardrailSensitiveInformationPolicyAction:
    return cast(GuardrailSensitiveInformationPolicyAction, data)
