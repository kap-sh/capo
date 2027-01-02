"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ComponentStatus``."""

from typing import Literal, TypeAlias, cast

ComponentStatus: TypeAlias = Literal[
    "DEPRECATED",
    "DISABLED",
    "ACTIVE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ComponentStatus:
    return cast(ComponentStatus, data)
