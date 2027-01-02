"""Generated from Smithy shape ``com.amazonaws.qapps#UserType``."""

from typing import Literal, TypeAlias, cast

UserType: TypeAlias = Literal[
    "owner",
    "user",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> UserType:
    return cast(UserType, data)
