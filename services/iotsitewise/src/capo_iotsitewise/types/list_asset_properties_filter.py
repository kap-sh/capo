"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListAssetPropertiesFilter``."""

from typing import Literal, TypeAlias

ListAssetPropertiesFilter: TypeAlias = Literal[
    "ALL",
    "BASE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListAssetPropertiesFilter) -> str:
    return value
