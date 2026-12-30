"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#SearchType``."""

from typing import Literal, TypeAlias

SearchType: TypeAlias = Literal[
    "HYBRID",
    "SEMANTIC",
]


# --- restJson1 ser/de ---
def serialize_json(value: SearchType) -> str:
    return value
