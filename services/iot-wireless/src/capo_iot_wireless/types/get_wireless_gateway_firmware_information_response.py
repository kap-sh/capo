"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessGatewayFirmwareInformationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_gateway_current_version


class GetWirelessGatewayFirmwareInformationResponse(TypedDict, closed=True):
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_gateway_current_version.LoRaWANGatewayCurrentVersion"
    ]
    """<p>Information about the wireless gateway's firmware.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWirelessGatewayFirmwareInformationResponse:
    out: GetWirelessGatewayFirmwareInformationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_gateway_current_version

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_gateway_current_version._deserialize_json(
                data["LoRaWAN"]
            )
        )
    return out
