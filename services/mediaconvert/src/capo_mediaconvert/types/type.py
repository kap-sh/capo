"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Type``."""

from typing import Literal, TypeAlias, cast

Type: TypeAlias = Literal[
    "SYSTEM",
    "CUSTOM",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Type:
    return cast(Type, data)
