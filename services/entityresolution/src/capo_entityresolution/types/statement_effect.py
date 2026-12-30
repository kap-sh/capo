"""Generated from Smithy shape ``com.amazonaws.entityresolution#StatementEffect``."""

from typing import Literal, TypeAlias

StatementEffect: TypeAlias = Literal[
    "Allow",
    "Deny",
]


# --- restJson1 ser/de ---
def serialize_json(value: StatementEffect) -> str:
    return value
