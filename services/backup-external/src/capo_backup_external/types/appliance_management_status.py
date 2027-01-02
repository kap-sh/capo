"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceManagementStatus``."""

from typing import Literal, TypeAlias, cast

ApplianceManagementStatus: TypeAlias = Literal[
    "PENDING",
    "AVAILABLE",
    "DELETING",
    "DELETED",
    "UPDATING",
    "DELETE_FAILED",
    "DISCONNECTED",
    "SUSPENDED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ApplianceManagementStatus:
    return cast(ApplianceManagementStatus, data)
