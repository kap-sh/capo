"""Generated from Smithy shape ``com.amazonaws.appmonetization#RequestScope``."""

from typing import Literal, TypeAlias, cast

"""The environment a request applies to."""
RequestScope: TypeAlias = Literal[
    "sandbox",
    "live",
]


# --- restJson1 ser/de ---
def serialize_json(value: RequestScope) -> str:
    return value


def deserialize_json(data: str) -> RequestScope:
    return cast(RequestScope, data)
