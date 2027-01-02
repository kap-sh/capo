"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#TargetDeviceStatus``."""

from typing import Literal, TypeAlias

TargetDeviceStatus: TypeAlias = Literal[
    "DEREGISTERED",
    "ARCHIVED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetDeviceStatus) -> str:
    return value
