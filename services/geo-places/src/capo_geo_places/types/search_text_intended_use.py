"""Generated from Smithy shape ``com.amazonaws.geoplaces#SearchTextIntendedUse``."""

from typing import Literal, TypeAlias

SearchTextIntendedUse: TypeAlias = Literal[
    "SingleUse",
    "Storage",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTextIntendedUse) -> str:
    return value
