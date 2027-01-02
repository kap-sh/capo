"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#Oauth2FlowType``."""

from typing import Literal, TypeAlias

Oauth2FlowType: TypeAlias = Literal[
    "USER_FEDERATION",
    "M2M",
    "ON_BEHALF_OF_TOKEN_EXCHANGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Oauth2FlowType) -> str:
    return value
