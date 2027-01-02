"""Generated from Smithy shape ``com.amazonaws.datazone#AttributeEntityType``."""

from typing import Literal, TypeAlias

AttributeEntityType: TypeAlias = Literal[
    "ASSET",
    "LISTING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeEntityType) -> str:
    return value
