"""Generated from Smithy shape ``com.amazonaws.iot#AuthorizerStatus``."""

from typing import Literal, TypeAlias, cast

AuthorizerStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizerStatus) -> str:
    return value


def _deserialize_json(data: str) -> AuthorizerStatus:
    return cast(AuthorizerStatus, data)
