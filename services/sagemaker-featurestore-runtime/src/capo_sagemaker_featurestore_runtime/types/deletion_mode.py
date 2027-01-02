"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#DeletionMode``."""

from typing import Literal, TypeAlias

DeletionMode: TypeAlias = Literal[
    "SoftDelete",
    "HardDelete",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeletionMode) -> str:
    return value
