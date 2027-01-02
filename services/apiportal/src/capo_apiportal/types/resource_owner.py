"""Generated from Smithy shape ``com.amazonaws.apiportal#ResourceOwner``."""

from typing import Literal, TypeAlias

ResourceOwner: TypeAlias = Literal[
    "ALL",
    "SELF",
    "OTHER_ACCOUNTS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceOwner) -> str:
    return value
