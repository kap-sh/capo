"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MemoryView``."""

from typing import Literal, TypeAlias

MemoryView: TypeAlias = Literal[
    "full",
    "without_decryption",
]


# --- restJson1 ser/de ---
def serialize_json(value: MemoryView) -> str:
    return value
