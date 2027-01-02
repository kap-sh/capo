"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#MemoryType``."""

from typing import Literal, TypeAlias

MemoryType: TypeAlias = Literal["SESSION_SUMMARY",]


# --- restJson1 ser/de ---
def _serialize_json(value: MemoryType) -> str:
    return value
