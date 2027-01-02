"""Generated from Smithy shape ``com.amazonaws.appintegrations#AuthType``."""

from typing import Literal, TypeAlias, cast

AuthType: TypeAlias = Literal[
    "API_KEY",
    "CONNECT_JWT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthType) -> str:
    return value


def _deserialize_json(data: str) -> AuthType:
    return cast(AuthType, data)
