"""Generated from Smithy shape ``com.amazonaws.wickr#Status``."""

from typing import Literal, TypeAlias

Status: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
    "FORCE_ENABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Status) -> str:
    return value
