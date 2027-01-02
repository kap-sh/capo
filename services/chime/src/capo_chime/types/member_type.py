"""Generated from Smithy shape ``com.amazonaws.chime#MemberType``."""

from typing import Literal, TypeAlias, cast

MemberType: TypeAlias = Literal[
    "User",
    "Bot",
    "Webhook",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> MemberType:
    return cast(MemberType, data)
