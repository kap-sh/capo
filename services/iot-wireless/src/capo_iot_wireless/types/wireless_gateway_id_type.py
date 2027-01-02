"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessGatewayIdType``."""

from typing import Literal, TypeAlias

WirelessGatewayIdType: TypeAlias = Literal[
    "GatewayEui",
    "WirelessGatewayId",
    "ThingName",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WirelessGatewayIdType) -> str:
    return value
