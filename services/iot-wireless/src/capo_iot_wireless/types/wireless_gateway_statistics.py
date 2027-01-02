"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessGatewayStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.description
    import capo_iot_wireless.types.iso_date_time_string
    import capo_iot_wireless.types.lo_ra_wan_gateway
    import capo_iot_wireless.types.wireless_gateway_arn
    import capo_iot_wireless.types.wireless_gateway_id
    import capo_iot_wireless.types.wireless_gateway_name


class WirelessGatewayStatistics(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.wireless_gateway_arn.WirelessGatewayArn"]
    """<p>The Amazon Resource Name of the resource.</p>"""
    id: NotRequired["capo_iot_wireless.types.wireless_gateway_id.WirelessGatewayId"]
    """<p>The ID of the wireless gateway reporting the data.</p>"""
    name: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_name.WirelessGatewayName"
    ]
    """<p>The name of the resource.</p>"""
    description: NotRequired["capo_iot_wireless.types.description.Description"]
    """<p>The description of the resource.</p>"""
    lo_ra_wan: NotRequired["capo_iot_wireless.types.lo_ra_wan_gateway.LoRaWANGateway"]
    """<p>LoRaWAN gateway info.</p>"""
    last_uplink_received_at: NotRequired[
        "capo_iot_wireless.types.iso_date_time_string.ISODateTimeString"
    ]
    """<p>The date and time when the most recent uplink was received.</p> <note> <p>This value is only valid for 3 months.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WirelessGatewayStatistics:
    out: WirelessGatewayStatistics = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_gateway

        out["lo_ra_wan"] = capo_iot_wireless.types.lo_ra_wan_gateway._deserialize_json(
            data["LoRaWAN"]
        )
    if data.get("LastUplinkReceivedAt") is not None:
        out["last_uplink_received_at"] = data["LastUplinkReceivedAt"]
    return out
