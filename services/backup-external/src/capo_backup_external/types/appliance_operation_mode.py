"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceOperationMode``."""

from typing import Literal, TypeAlias, cast

ApplianceOperationMode: TypeAlias = Literal[
    "PENDING",
    "RUNNING",
    "PAUSED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ApplianceOperationMode:
    return cast(ApplianceOperationMode, data)
