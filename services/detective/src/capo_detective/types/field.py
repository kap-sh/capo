"""Generated from Smithy shape ``com.amazonaws.detective#Field``."""

from typing import Literal, TypeAlias

Field: TypeAlias = Literal[
    "SEVERITY",
    "STATUS",
    "CREATED_TIME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Field) -> str:
    return value
