"""Generated from Smithy shape ``com.amazonaws.appmonetization#ValueKind``."""

from typing import Literal, TypeAlias, cast

"""What kind of value an app gives its users."""
ValueKind: TypeAlias = Literal[
    "PRODUCTIVITY",
    "EXPERIENTIAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: ValueKind) -> str:
    return value


def deserialize_json(data: str) -> ValueKind:
    return cast(ValueKind, data)
