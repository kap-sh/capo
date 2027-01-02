"""Generated from Smithy shape ``com.amazonaws.iotsitewise#TargetResourceType``."""

from typing import Literal, TypeAlias

TargetResourceType: TypeAlias = Literal[
    "ASSET",
    "COMPUTATION_MODEL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetResourceType) -> str:
    return value
