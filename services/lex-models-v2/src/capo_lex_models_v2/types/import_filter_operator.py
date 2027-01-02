"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ImportFilterOperator``."""

from typing import Literal, TypeAlias

ImportFilterOperator: TypeAlias = Literal[
    "CO",
    "EQ",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ImportFilterOperator) -> str:
    return value
