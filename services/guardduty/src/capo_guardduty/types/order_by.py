"""Generated from Smithy shape ``com.amazonaws.guardduty#OrderBy``."""

from typing import Literal, TypeAlias

OrderBy: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrderBy) -> str:
    return value
