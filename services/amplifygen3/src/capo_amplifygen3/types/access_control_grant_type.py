"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessControlGrantType``."""

from typing import Literal, TypeAlias, cast

AccessControlGrantType: TypeAlias = Literal[
    "CODE",
    "CODE_WITH_PKCE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlGrantType) -> str:
    return value


def _deserialize_json(data: str) -> AccessControlGrantType:
    return cast(AccessControlGrantType, data)
