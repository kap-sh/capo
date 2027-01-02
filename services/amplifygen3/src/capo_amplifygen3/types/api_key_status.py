"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ApiKeyStatus``."""

from typing import Literal, TypeAlias, cast

ApiKeyStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApiKeyStatus) -> str:
    return value


def _deserialize_json(data: str) -> ApiKeyStatus:
    return cast(ApiKeyStatus, data)
