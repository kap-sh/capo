"""Generated from Smithy shape ``com.amazonaws.apigateway#ApiKeysFormat``."""

from typing import Literal, TypeAlias

ApiKeysFormat: TypeAlias = Literal["csv",]


# --- restJson1 ser/de ---
def serialize_json(value: ApiKeysFormat) -> str:
    return value
