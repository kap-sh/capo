"""Generated from Smithy shape ``com.amazonaws.finspacedata#ApiAccess``."""

from typing import Literal, TypeAlias, cast

ApiAccess: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApiAccess) -> str:
    return value


def _deserialize_json(data: str) -> ApiAccess:
    return cast(ApiAccess, data)
