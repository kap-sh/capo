"""Generated from Smithy shape ``com.amazonaws.iotwireless#EventNotificationResourceType``."""

from typing import Literal, TypeAlias

EventNotificationResourceType: TypeAlias = Literal[
    "SidewalkAccount",
    "WirelessDevice",
    "WirelessGateway",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EventNotificationResourceType) -> str:
    return value
