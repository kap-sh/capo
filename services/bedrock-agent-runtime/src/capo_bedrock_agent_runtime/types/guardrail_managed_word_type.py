"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailManagedWordType``."""

from typing import Literal, TypeAlias, cast

GuardrailManagedWordType: TypeAlias = Literal["PROFANITY",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GuardrailManagedWordType:
    return cast(GuardrailManagedWordType, data)
