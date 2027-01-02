"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppDriftStatusType``."""

from typing import Literal, TypeAlias, cast

AppDriftStatusType: TypeAlias = Literal[
    "NotChecked",
    "NotDetected",
    "Detected",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AppDriftStatusType:
    return cast(AppDriftStatusType, data)
