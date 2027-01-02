"""Generated from Smithy shape ``com.amazonaws.datazone#LineageImportStatus``."""

from typing import Literal, TypeAlias, cast

LineageImportStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCESS",
    "FAILED",
    "PARTIALLY_SUCCEEDED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> LineageImportStatus:
    return cast(LineageImportStatus, data)
