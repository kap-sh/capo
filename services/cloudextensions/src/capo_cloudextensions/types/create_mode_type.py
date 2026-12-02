"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CreateModeType``."""

from typing import Literal, TypeAlias, cast

"""Controls the visibility of files created by an extension."""
CreateModeType: TypeAlias = Literal[
    "PRIVATE",
    "PUBLIC",
]


# --- restJson1 ser/de ---
def serialize_json(value: CreateModeType) -> str:
    return value


def deserialize_json(data: str) -> CreateModeType:
    return cast(CreateModeType, data)
