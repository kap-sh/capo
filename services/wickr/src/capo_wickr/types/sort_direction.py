"""Generated from Smithy shape ``com.amazonaws.wickr#SortDirection``."""

from typing import Literal, TypeAlias

SortDirection: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SortDirection) -> str:
    return value
