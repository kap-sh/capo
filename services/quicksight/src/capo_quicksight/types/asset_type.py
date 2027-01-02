"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetType``."""

from typing import Literal, TypeAlias, cast

AssetType: TypeAlias = Literal[
    "AGENT",
    "SPACE",
    "KNOWLEDGE_BASE",
    "FLOW",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetType) -> str:
    return value


def _deserialize_json(data: str) -> AssetType:
    return cast(AssetType, data)
