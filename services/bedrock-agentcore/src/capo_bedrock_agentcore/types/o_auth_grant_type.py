"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#OAuthGrantType``."""

from typing import Literal, TypeAlias

OAuthGrantType: TypeAlias = Literal[
    "CLIENT_CREDENTIALS",
    "AUTHORIZATION_CODE",
    "TOKEN_EXCHANGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OAuthGrantType) -> str:
    return value
