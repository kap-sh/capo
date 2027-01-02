"""Generated from Smithy shape ``com.amazonaws.schemas#Type``."""

from typing import Literal, TypeAlias, cast

Type: TypeAlias = Literal[
    "OpenApi3",
    "JSONSchemaDraft4",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Type) -> str:
    return value


def _deserialize_json(data: str) -> Type:
    return cast(Type, data)
