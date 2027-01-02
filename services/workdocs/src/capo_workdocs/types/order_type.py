"""Generated from Smithy shape ``com.amazonaws.workdocs#OrderType``."""

from typing import Literal, TypeAlias

OrderType: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrderType) -> str:
    return value
