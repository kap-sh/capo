"""Generated from Smithy shape ``com.amazonaws.iotwireless#DeviceProfileType``."""

from typing import Literal, TypeAlias

DeviceProfileType: TypeAlias = Literal[
    "Sidewalk",
    "LoRaWAN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceProfileType) -> str:
    return value
