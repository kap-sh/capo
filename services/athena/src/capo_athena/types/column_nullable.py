"""Generated from Smithy shape ``com.amazonaws.athena#ColumnNullable``."""

from typing import Literal, TypeAlias, cast

ColumnNullable: TypeAlias = Literal[
    "NOT_NULL",
    "NULLABLE",
    "UNKNOWN",
]


# --- restJson1 ser/de ---
def serialize_json(value: ColumnNullable) -> str:
    return value


def deserialize_json(data: str) -> ColumnNullable:
    return cast(ColumnNullable, data)
