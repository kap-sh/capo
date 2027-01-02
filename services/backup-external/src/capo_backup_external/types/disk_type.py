"""Generated from Smithy shape ``com.amazonaws.backupexternal#DiskType``."""

from typing import Literal, TypeAlias, cast

DiskType: TypeAlias = Literal[
    "DATA",
    "METADATA",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DiskType) -> str:
    return value


def _deserialize_json(data: str) -> DiskType:
    return cast(DiskType, data)
