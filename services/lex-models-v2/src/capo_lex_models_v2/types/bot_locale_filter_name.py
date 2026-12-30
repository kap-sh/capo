"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotLocaleFilterName``."""

from typing import Literal, TypeAlias

BotLocaleFilterName: TypeAlias = Literal["BotLocaleName",]


# --- restJson1 ser/de ---
def serialize_json(value: BotLocaleFilterName) -> str:
    return value
