"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RedirectStatusCode``."""

from typing import Literal, TypeAlias, cast

RedirectStatusCode: TypeAlias = Literal[
    "HTTP_301",
    "HTTP_302",
    "HTTP_307",
    "HTTP_308",
]


# --- restJson1 ser/de ---
def serialize_json(value: RedirectStatusCode) -> str:
    return value


def deserialize_json(data: str) -> RedirectStatusCode:
    return cast(RedirectStatusCode, data)
