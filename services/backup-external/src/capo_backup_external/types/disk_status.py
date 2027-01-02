"""Generated from Smithy shape ``com.amazonaws.backupexternal#DiskStatus``."""

from typing import Literal, TypeAlias, cast

DiskStatus: TypeAlias = Literal[
    "AVAILABLE",
    "ASSOCIATED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DiskStatus:
    return cast(DiskStatus, data)
