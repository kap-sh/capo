"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessDeviceIdType``."""

from typing import Literal, TypeAlias

WirelessDeviceIdType: TypeAlias = Literal[
    "WirelessDeviceId",
    "DevEui",
    "ThingName",
    "SidewalkManufacturingSn",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WirelessDeviceIdType) -> str:
    return value
