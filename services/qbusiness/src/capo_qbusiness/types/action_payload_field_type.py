"""Generated from Smithy shape ``com.amazonaws.qbusiness#ActionPayloadFieldType``."""

from typing import Literal, TypeAlias, cast

ActionPayloadFieldType: TypeAlias = Literal[
    "STRING",
    "NUMBER",
    "ARRAY",
    "BOOLEAN",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ActionPayloadFieldType:
    return cast(ActionPayloadFieldType, data)
