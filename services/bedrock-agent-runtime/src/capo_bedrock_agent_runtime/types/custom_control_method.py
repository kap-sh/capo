"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#CustomControlMethod``."""

from typing import Literal, TypeAlias

CustomControlMethod: TypeAlias = Literal["RETURN_CONTROL",]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomControlMethod) -> str:
    return value
