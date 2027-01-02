"""Generated from Smithy shape ``com.amazonaws.connect#Visibility``."""

from typing import Literal, TypeAlias, cast

Visibility: TypeAlias = Literal[
    "ALL",
    "ASSIGNED",
    "PUBLIC",
    "NONE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Visibility) -> str:
    return value


def _deserialize_json(data: str) -> Visibility:
    return cast(Visibility, data)
