"""Generated from Smithy shape ``com.amazonaws.connect#MonitorCapability``."""

from typing import Literal, TypeAlias

MonitorCapability: TypeAlias = Literal[
    "SILENT_MONITOR",
    "BARGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MonitorCapability) -> str:
    return value
