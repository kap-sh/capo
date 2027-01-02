"""Generated from Smithy shape ``com.amazonaws.iotwireless#CreateWirelessGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_device_id
    import capo_iot_wireless.types.wireless_gateway_arn


class CreateWirelessGatewayResponse(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.wireless_gateway_arn.WirelessGatewayArn"]
    """<p>The Amazon Resource Name of the new resource.</p>"""
    id: NotRequired["capo_iot_wireless.types.wireless_device_id.WirelessDeviceId"]
    """<p>The ID of the new wireless gateway.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWirelessGatewayResponse:
    out: CreateWirelessGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
