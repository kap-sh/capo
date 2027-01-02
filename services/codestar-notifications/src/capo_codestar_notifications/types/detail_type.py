"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#DetailType``."""

from typing import Literal, TypeAlias, cast

DetailType: TypeAlias = Literal[
    "BASIC",
    "FULL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DetailType) -> str:
    return value


def _deserialize_json(data: str) -> DetailType:
    return cast(DetailType, data)
