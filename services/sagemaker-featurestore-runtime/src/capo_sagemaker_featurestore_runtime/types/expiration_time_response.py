"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#ExpirationTimeResponse``."""

from typing import Literal, TypeAlias

ExpirationTimeResponse: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restJson1 ser/de ---
def serialize_json(value: ExpirationTimeResponse) -> str:
    return value
