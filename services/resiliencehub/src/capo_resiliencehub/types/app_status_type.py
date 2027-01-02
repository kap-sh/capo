"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppStatusType``."""

from typing import Literal, TypeAlias, cast

AppStatusType: TypeAlias = Literal[
    "Active",
    "Deleting",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AppStatusType:
    return cast(AppStatusType, data)
