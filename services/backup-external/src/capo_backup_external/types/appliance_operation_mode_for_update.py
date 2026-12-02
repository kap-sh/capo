"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceOperationModeForUpdate``."""

from typing import Literal, TypeAlias, cast

"""The operation mode an appliance can be set to. `PENDING` is absent because it is reached only while an appliance is being brought up, and cannot be requested."""
ApplianceOperationModeForUpdate: TypeAlias = Literal[
    "RUNNING",
    "PAUSED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApplianceOperationModeForUpdate) -> str:
    return value


def deserialize_json(data: str) -> ApplianceOperationModeForUpdate:
    return cast(ApplianceOperationModeForUpdate, data)
