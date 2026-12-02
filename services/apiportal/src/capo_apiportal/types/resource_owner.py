"""Generated from Smithy shape ``com.amazonaws.apiportal#ResourceOwner``."""

from typing import Literal, TypeAlias, cast

ResourceOwner: TypeAlias = Literal[
    "ALL",
    "SELF",
    "OTHER_ACCOUNTS",
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceOwner) -> str:
    return value


def deserialize_json(data: str) -> ResourceOwner:
    return cast(ResourceOwner, data)
