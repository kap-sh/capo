"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaFilesystemPermission``."""

from typing import Literal, TypeAlias

LambdaFilesystemPermission: TypeAlias = Literal[
    "ro",
    "rw",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaFilesystemPermission) -> str:
    return value
