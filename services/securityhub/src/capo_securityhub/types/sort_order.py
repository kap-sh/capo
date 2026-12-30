"""Generated from Smithy shape ``com.amazonaws.securityhub#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "asc",
    "desc",
]


# --- restJson1 ser/de ---
def serialize_json(value: SortOrder) -> str:
    return value
