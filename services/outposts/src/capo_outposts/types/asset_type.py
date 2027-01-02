"""Generated from Smithy shape ``com.amazonaws.outposts#AssetType``."""

from typing import Literal, TypeAlias, cast

AssetType: TypeAlias = Literal[
    "COMPUTE",
    "STORAGE",
    "POWERSHELF",
    "SWITCH",
    "NETWORKING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetType) -> str:
    return value


def _deserialize_json(data: str) -> AssetType:
    return cast(AssetType, data)
