"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileOwnerType``."""

from typing import Literal, TypeAlias

ProfileOwnerType: TypeAlias = Literal[
    "SELF",
    "SHARED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProfileOwnerType) -> str:
    return value
