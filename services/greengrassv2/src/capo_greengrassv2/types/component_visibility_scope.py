"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentVisibilityScope``."""

from typing import Literal, TypeAlias

ComponentVisibilityScope: TypeAlias = Literal[
    "PRIVATE",
    "PUBLIC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentVisibilityScope) -> str:
    return value
