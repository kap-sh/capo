"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ResourceStatus``."""

from typing import Literal, TypeAlias

ResourceStatus: TypeAlias = Literal[
    "AVAILABLE",
    "DELETED",
    "DEPRECATED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceStatus) -> str:
    return value
