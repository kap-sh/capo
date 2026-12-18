"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessGatewayStatisticsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_gateway_id


class GetWirelessGatewayStatisticsRequest(TypedDict, closed=True):
    wireless_gateway_id: "capo_iot_wireless.types.wireless_gateway_id.WirelessGatewayId"
    """<p>The ID of the wireless gateway for which to get the data.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetWirelessGatewayStatisticsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetWirelessGatewayStatisticsRequest:
    out: GetWirelessGatewayStatisticsRequest = {}  # type: ignore[typeddict-item]
    if data.get("WirelessGatewayId") is not None:
        out["wireless_gateway_id"] = data["WirelessGatewayId"]
    else:
        out["wireless_gateway_id"] = ""
    return out
