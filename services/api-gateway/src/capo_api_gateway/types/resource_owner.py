"""Generated from Smithy shape ``com.amazonaws.apigateway#ResourceOwner``."""

from typing import Literal, TypeAlias

ResourceOwner: TypeAlias = Literal[
    "SELF",
    "OTHER_ACCOUNTS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceOwner) -> str:
    return value
