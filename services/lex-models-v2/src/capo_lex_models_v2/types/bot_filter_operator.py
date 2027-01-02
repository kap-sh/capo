"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotFilterOperator``."""

from typing import Literal, TypeAlias

BotFilterOperator: TypeAlias = Literal[
    "CO",
    "EQ",
    "NE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BotFilterOperator) -> str:
    return value
