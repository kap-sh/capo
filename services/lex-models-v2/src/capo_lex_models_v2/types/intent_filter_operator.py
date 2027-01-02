"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#IntentFilterOperator``."""

from typing import Literal, TypeAlias

IntentFilterOperator: TypeAlias = Literal[
    "CO",
    "EQ",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterOperator) -> str:
    return value
