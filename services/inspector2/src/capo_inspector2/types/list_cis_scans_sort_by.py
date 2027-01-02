"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScansSortBy``."""

from typing import Literal, TypeAlias

ListCisScansSortBy: TypeAlias = Literal[
    "STATUS",
    "SCHEDULED_BY",
    "SCAN_START_DATE",
    "FAILED_CHECKS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListCisScansSortBy) -> str:
    return value
