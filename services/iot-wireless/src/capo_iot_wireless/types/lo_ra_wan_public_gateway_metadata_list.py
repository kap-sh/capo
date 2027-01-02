"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANPublicGatewayMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_public_gateway_metadata

LoRaWANPublicGatewayMetadataList: TypeAlias = list[
    "capo_iot_wireless.types.lo_ra_wan_public_gateway_metadata.LoRaWANPublicGatewayMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LoRaWANPublicGatewayMetadataList:
    import capo_iot_wireless.types.lo_ra_wan_public_gateway_metadata

    out: LoRaWANPublicGatewayMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.lo_ra_wan_public_gateway_metadata._deserialize_json(
                item
            )
        )
    return out
