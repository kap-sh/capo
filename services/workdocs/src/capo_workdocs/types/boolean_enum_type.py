"""Generated from Smithy shape ``com.amazonaws.workdocs#BooleanEnumType``."""

from typing import Literal, TypeAlias

BooleanEnumType: TypeAlias = Literal[
    "TRUE",
    "FALSE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BooleanEnumType) -> str:
    return value
