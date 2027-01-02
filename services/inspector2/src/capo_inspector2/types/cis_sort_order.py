"""Generated from Smithy shape ``com.amazonaws.inspector2#CisSortOrder``."""

from typing import Literal, TypeAlias

CisSortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisSortOrder) -> str:
    return value
