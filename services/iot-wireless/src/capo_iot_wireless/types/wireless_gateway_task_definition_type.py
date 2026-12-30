"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessGatewayTaskDefinitionType``."""

from typing import Literal, TypeAlias

WirelessGatewayTaskDefinitionType: TypeAlias = Literal["UPDATE",]


# --- restJson1 ser/de ---
def serialize_json(value: WirelessGatewayTaskDefinitionType) -> str:
    return value
