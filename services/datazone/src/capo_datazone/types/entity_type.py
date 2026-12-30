"""Generated from Smithy shape ``com.amazonaws.datazone#EntityType``."""

from typing import Literal, TypeAlias

EntityType: TypeAlias = Literal[
    "ASSET",
    "DATA_PRODUCT",
]


# --- restJson1 ser/de ---
def serialize_json(value: EntityType) -> str:
    return value
