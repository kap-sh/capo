"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotFilterName``."""

from typing import Literal, TypeAlias

BotFilterName: TypeAlias = Literal[
    "BotName",
    "BotType",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BotFilterName) -> str:
    return value
