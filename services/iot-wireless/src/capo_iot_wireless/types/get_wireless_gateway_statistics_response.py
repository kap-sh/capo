"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessGatewayStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.connection_status
    import capo_iot_wireless.types.iso_date_time_string
    import capo_iot_wireless.types.wireless_gateway_id


class GetWirelessGatewayStatisticsResponse(TypedDict, closed=True):
    wireless_gateway_id: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_id.WirelessGatewayId"
    ]
    """<p>The ID of the wireless gateway.</p>"""
    last_uplink_received_at: NotRequired[
        "capo_iot_wireless.types.iso_date_time_string.ISODateTimeString"
    ]
    """<p>The date and time when the most recent uplink was received.</p> <note> <p>This value is only valid for 3 months.</p> </note>"""
    connection_status: NotRequired[
        "capo_iot_wireless.types.connection_status.ConnectionStatus"
    ]
    """<p>The connection status of the wireless gateway.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWirelessGatewayStatisticsResponse:
    out: GetWirelessGatewayStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("WirelessGatewayId") is not None:
        out["wireless_gateway_id"] = data["WirelessGatewayId"]
    if data.get("LastUplinkReceivedAt") is not None:
        out["last_uplink_received_at"] = data["LastUplinkReceivedAt"]
    if data.get("ConnectionStatus") is not None:
        import capo_iot_wireless.types.connection_status

        out["connection_status"] = (
            capo_iot_wireless.types.connection_status._deserialize_json(
                data["ConnectionStatus"]
            )
        )
    return out
