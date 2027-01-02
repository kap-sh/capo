"""Generated from Smithy shape ``com.amazonaws.wickr#UserStatus``."""

from typing import Literal, TypeAlias

UserStatus: TypeAlias = Literal[
    1,
    2,
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserStatus) -> int:
    return value
