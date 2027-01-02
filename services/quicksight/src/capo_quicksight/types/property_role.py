"""Generated from Smithy shape ``com.amazonaws.quicksight#PropertyRole``."""

from typing import Literal, TypeAlias, cast

PropertyRole: TypeAlias = Literal[
    "PRIMARY",
    "ID",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PropertyRole) -> str:
    return value


def _deserialize_json(data: str) -> PropertyRole:
    return cast(PropertyRole, data)
