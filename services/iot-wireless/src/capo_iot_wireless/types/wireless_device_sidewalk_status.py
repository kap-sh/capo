"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessDeviceSidewalkStatus``."""

from typing import Literal, TypeAlias, cast

WirelessDeviceSidewalkStatus: TypeAlias = Literal[
    "PROVISIONED",
    "REGISTERED",
    "ACTIVATED",
    "UNKNOWN",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> WirelessDeviceSidewalkStatus:
    return cast(WirelessDeviceSidewalkStatus, data)
