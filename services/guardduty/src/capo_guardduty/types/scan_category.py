"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanCategory``."""

from typing import Literal, TypeAlias, cast

ScanCategory: TypeAlias = Literal[
    "FULL_SCAN",
    "INCREMENTAL_SCAN",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ScanCategory:
    return cast(ScanCategory, data)
