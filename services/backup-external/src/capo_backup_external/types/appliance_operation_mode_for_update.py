"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceOperationModeForUpdate``."""

from typing import Literal, TypeAlias

"""The operation mode an appliance can be set to. `PENDING` is absent because it is reached only while an appliance is being brought up, and cannot be requested."""
ApplianceOperationModeForUpdate: TypeAlias = Literal[
    "RUNNING",
    "PAUSED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplianceOperationModeForUpdate) -> str:
    return value
