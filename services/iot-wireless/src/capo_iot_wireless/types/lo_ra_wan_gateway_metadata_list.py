"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANGatewayMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_gateway_metadata

LoRaWANGatewayMetadataList: TypeAlias = list[
    "capo_iot_wireless.types.lo_ra_wan_gateway_metadata.LoRaWANGatewayMetadata"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> LoRaWANGatewayMetadataList:
    import capo_iot_wireless.types.lo_ra_wan_gateway_metadata

    out: LoRaWANGatewayMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.lo_ra_wan_gateway_metadata.deserialize_json(item)
        )
    return out
