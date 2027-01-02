"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AutoRefreshMode``."""

from typing import Literal, TypeAlias, cast

AutoRefreshMode: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AutoRefreshMode:
    return cast(AutoRefreshMode, data)
