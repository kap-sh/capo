"""Generated from Smithy shape ``com.amazonaws.apiportal#Visibility``."""

from typing import Literal, TypeAlias, cast

"""Whether a discovered API is reachable publicly or only from within a private network."""
Visibility: TypeAlias = Literal[
    "PUBLIC",
    "PRIVATE",
]


# --- restJson1 ser/de ---
def serialize_json(value: Visibility) -> str:
    return value


def deserialize_json(data: str) -> Visibility:
    return cast(Visibility, data)
