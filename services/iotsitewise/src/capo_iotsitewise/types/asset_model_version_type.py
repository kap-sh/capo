"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelVersionType``."""

from typing import Literal, TypeAlias

AssetModelVersionType: TypeAlias = Literal[
    "LATEST",
    "ACTIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelVersionType) -> str:
    return value
