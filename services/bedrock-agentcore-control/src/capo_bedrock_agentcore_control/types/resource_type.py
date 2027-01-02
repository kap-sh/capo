"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ResourceType``."""

from typing import Literal, TypeAlias

ResourceType: TypeAlias = Literal[
    "SYSTEM",
    "CUSTOM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceType) -> str:
    return value
