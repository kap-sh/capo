"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessControlTokenType``."""

from typing import Literal, TypeAlias, cast

AccessControlTokenType: TypeAlias = Literal[
    "ID",
    "ACCESS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlTokenType) -> str:
    return value


def _deserialize_json(data: str) -> AccessControlTokenType:
    return cast(AccessControlTokenType, data)
