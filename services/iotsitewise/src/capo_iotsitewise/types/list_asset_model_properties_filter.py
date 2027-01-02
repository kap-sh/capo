"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListAssetModelPropertiesFilter``."""

from typing import Literal, TypeAlias

ListAssetModelPropertiesFilter: TypeAlias = Literal[
    "ALL",
    "BASE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListAssetModelPropertiesFilter) -> str:
    return value
