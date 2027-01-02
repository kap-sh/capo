"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AttributeType``."""

from typing import Literal, TypeAlias

AttributeType: TypeAlias = Literal[
    "STRING",
    "NUMBER",
    "BOOLEAN",
    "STRING_LIST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeType) -> str:
    return value
