"""Generated from Smithy shape ``com.amazonaws.bedrock#AttributeType``."""

from typing import Literal, TypeAlias, cast

AttributeType: TypeAlias = Literal[
    "STRING",
    "NUMBER",
    "BOOLEAN",
    "STRING_LIST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeType) -> str:
    return value


def _deserialize_json(data: str) -> AttributeType:
    return cast(AttributeType, data)
