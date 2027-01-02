"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScansDetailLevel``."""

from typing import Literal, TypeAlias

ListCisScansDetailLevel: TypeAlias = Literal[
    "ORGANIZATION",
    "MEMBER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListCisScansDetailLevel) -> str:
    return value
