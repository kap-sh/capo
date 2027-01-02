"""Generated from Smithy shape ``com.amazonaws.apiportal#HttpMethod``."""

from typing import Literal, TypeAlias, cast

HttpMethod: TypeAlias = Literal[
    "GET",
    "POST",
    "PUT",
    "DELETE",
    "PATCH",
    "ANY",
    "HEAD",
    "OPTIONS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HttpMethod) -> str:
    return value


def _deserialize_json(data: str) -> HttpMethod:
    return cast(HttpMethod, data)
