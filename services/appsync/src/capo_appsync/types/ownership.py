"""Generated from Smithy shape ``com.amazonaws.appsync#Ownership``."""

from typing import Literal, TypeAlias

Ownership: TypeAlias = Literal[
    "CURRENT_ACCOUNT",
    "OTHER_ACCOUNTS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ownership) -> str:
    return value
