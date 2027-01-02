"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InputQueryType``."""

from typing import Literal, TypeAlias

InputQueryType: TypeAlias = Literal["TEXT",]


# --- restJson1 ser/de ---
def _serialize_json(value: InputQueryType) -> str:
    return value
