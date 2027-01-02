"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ClientAuthenticationMethod``."""

from typing import Literal, TypeAlias, cast

ClientAuthenticationMethod: TypeAlias = Literal[
    "CLIENT_SECRET_BASIC",
    "CLIENT_SECRET_POST",
    "NONE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ClientAuthenticationMethod) -> str:
    return value


def _deserialize_json(data: str) -> ClientAuthenticationMethod:
    return cast(ClientAuthenticationMethod, data)
