"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#SearchFieldOperator``."""

from typing import Literal, TypeAlias

SearchFieldOperator: TypeAlias = Literal[
    "EQUALS",
    "INCLUDES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchFieldOperator) -> str:
    return value
