"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ResourceType``."""

from typing import Literal, TypeAlias

ResourceType: TypeAlias = Literal[
    "PORTAL",
    "PROJECT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceType) -> str:
    return value
