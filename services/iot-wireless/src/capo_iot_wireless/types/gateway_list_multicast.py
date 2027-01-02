"""Generated from Smithy shape ``com.amazonaws.iotwireless#GatewayListMulticast``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_gateway_id

GatewayListMulticast: TypeAlias = list[
    "capo_iot_wireless.types.wireless_gateway_id.WirelessGatewayId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GatewayListMulticast) -> list:
    return list(value)


def _deserialize_json(data: list) -> GatewayListMulticast:
    return [item for item in data if item is not None]
