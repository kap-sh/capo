"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ParameterType``."""

from typing import Literal, TypeAlias

ParameterType: TypeAlias = Literal[
    "string",
    "number",
    "integer",
    "boolean",
    "array",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterType) -> str:
    return value
