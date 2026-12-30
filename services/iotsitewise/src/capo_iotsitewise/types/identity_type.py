"""Generated from Smithy shape ``com.amazonaws.iotsitewise#IdentityType``."""

from typing import Literal, TypeAlias

IdentityType: TypeAlias = Literal[
    "USER",
    "GROUP",
    "IAM",
]


# --- restJson1 ser/de ---
def serialize_json(value: IdentityType) -> str:
    return value
