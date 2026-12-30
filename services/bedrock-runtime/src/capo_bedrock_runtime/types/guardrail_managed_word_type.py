"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailManagedWordType``."""

from typing import Literal, TypeAlias, cast

GuardrailManagedWordType: TypeAlias = Literal["PROFANITY",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> GuardrailManagedWordType:
    return cast(GuardrailManagedWordType, data)
