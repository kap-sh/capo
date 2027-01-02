"""Generated from Smithy shape ``com.amazonaws.connect#DeviceType``."""

from typing import Literal, TypeAlias

DeviceType: TypeAlias = Literal[
    "GCM",
    "APNS",
    "APNS_SANDBOX",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceType) -> str:
    return value
