"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#GrantType``."""

from typing import Literal, TypeAlias, cast

"""An OAuth 2.0 grant type. A credential provider declares the grant types it is allowed to use when it is created, and a token request names the grant to use for that call. Requesting a grant the provider does not allow is rejected."""
GrantType: TypeAlias = Literal[
    "CLIENT_CREDENTIALS",
    "TOKEN_EXCHANGE",
    "JWT_AUTHORIZATION_GRANT",
    "AUTHORIZATION_CODE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GrantType) -> str:
    return value


def _deserialize_json(data: str) -> GrantType:
    return cast(GrantType, data)
